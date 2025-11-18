#!/usr/bin/env python3
"""CLI tool for GEO Auditor."""

import sys
import argparse
from pathlib import Path

# Add parent directory to path to import geo_auditor
sys.path.insert(0, str(Path(__file__).parent.parent))

from geo_auditor import (
    crawl_url, crawl_sitemap, discover_sitemap,
    extract_content, compute_features, score_page,
    generate_suggestions
)
from geo_auditor.utils import (
    save_results_json, save_results_csv, format_score_display
)
from geo_auditor.scoring import DEFAULT_QUERIES


def print_results(result: dict, show_details: bool = True):
    """Print scan results to console."""
    print("\n" + "="*60)
    print(f"GEO AUDIT RESULTS")
    print("="*60)
    print(f"\nURL: {result['url']}")
    print(f"\n🎯 Overall GEO Score: {format_score_display(result['geo_score'])}/100")
    
    print("\n📊 Sub-Scores:")
    sub_scores = result['sub_scores']
    print(f"  Retrievability:     {format_score_display(sub_scores['retrievability'])}/100")
    print(f"  Content Structure:  {format_score_display(sub_scores['content_structure'])}/100")
    print(f"  Citeability:        {format_score_display(sub_scores['citeability'])}/100")
    print(f"  Readability:        {format_score_display(sub_scores['readability'])}/100")
    print(f"  Metadata Quality:   {format_score_display(sub_scores['metadata_quality'])}/100")
    
    if show_details and 'suggestions' in result:
        print("\n💡 Suggestions for Improvement:")
        for i, sugg in enumerate(result['suggestions'][:5], 1):
            priority_icon = "🔴" if sugg['priority'] == 'HIGH' else "🟡" if sugg['priority'] == 'MEDIUM' else "🟢"
            print(f"\n  {i}. {priority_icon} [{sugg['category']}]")
            print(f"     {sugg['suggestion']}")
    
    print("\n" + "="*60 + "\n")


def scan_url(url: str, queries: list = None, output: str = None, 
             output_format: str = None):
    """Scan a single URL."""
    print(f"Scanning {url}...")
    
    # Use default queries if none provided
    if queries is None:
        queries = DEFAULT_QUERIES
    
    # Crawl URL
    crawl_result = crawl_url(url)
    
    if crawl_result['error']:
        print(f"Error: {crawl_result['error']}")
        return None
    
    print("Extracting content...")
    content = extract_content(crawl_result['html'])
    
    print("Computing features...")
    features = compute_features(content, content['text_content'])
    
    print("Scoring page...")
    result = score_page(url, content, features, queries)
    
    print("Generating suggestions...")
    suggestions = generate_suggestions(features, result['sub_scores'])
    result['suggestions'] = suggestions
    result['features'] = features
    
    # Display results
    print_results(result)
    
    # Save if output specified
    if output:
        if output_format == 'csv':
            save_results_csv([result], output)
        else:
            save_results_json(result, output)
    
    return result


def scan_site(sitemap_url_or_domain: str, queries: list = None, 
              output: str = None, output_format: str = None, max_pages: int = 10):
    """Scan multiple URLs from a sitemap."""
    print(f"Discovering URLs from {sitemap_url_or_domain}...")
    
    # Check if it's a sitemap URL or domain
    if 'sitemap' in sitemap_url_or_domain.lower():
        urls = crawl_sitemap(sitemap_url_or_domain, max_urls=max_pages)
    else:
        # Try to discover sitemap
        sitemap_url = discover_sitemap(sitemap_url_or_domain)
        if sitemap_url:
            print(f"Found sitemap: {sitemap_url}")
            urls = crawl_sitemap(sitemap_url, max_urls=max_pages)
        else:
            print(f"No sitemap found. Scanning only the homepage.")
            urls = [sitemap_url_or_domain]
    
    if not urls:
        print("No URLs found to scan.")
        return
    
    print(f"\nFound {len(urls)} URLs to scan\n")
    
    # Use default queries if none provided
    if queries is None:
        queries = DEFAULT_QUERIES
    
    results = []
    
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] Scanning {url}...")
        
        try:
            crawl_result = crawl_url(url)
            
            if crawl_result['error']:
                print(f"  ⚠️  Error: {crawl_result['error']}")
                continue
            
            content = extract_content(crawl_result['html'])
            features = compute_features(content, content['text_content'])
            result = score_page(url, content, features, queries)
            suggestions = generate_suggestions(features, result['sub_scores'])
            result['suggestions'] = suggestions
            
            results.append(result)
            print(f"  ✓ GEO Score: {format_score_display(result['geo_score'])}/100")
            
        except Exception as e:
            print(f"  ⚠️  Error processing: {str(e)}")
            continue
    
    # Summary
    if results:
        print("\n" + "="*60)
        print("SUMMARY")
        print("="*60)
        avg_score = sum(r['geo_score'] for r in results) / len(results)
        print(f"\nScanned: {len(results)} pages")
        print(f"Average GEO Score: {format_score_display(avg_score)}/100")
        print("\nTop Pages:")
        sorted_results = sorted(results, key=lambda x: x['geo_score'], reverse=True)
        for i, r in enumerate(sorted_results[:3], 1):
            print(f"  {i}. {format_score_display(r['geo_score'])} - {r['url']}")
        print("="*60 + "\n")
    
    # Save if output specified
    if output and results:
        if output_format == 'csv':
            save_results_csv(results, output)
        else:
            save_results_json(results, output)
    
    return results


def main():
    parser = argparse.ArgumentParser(
        description='GEO Auditor - Assess Generative Engine Optimization readiness',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""Examples:
  geo scan https://example.com
  geo scan https://example.com --output results.json
  geo scan https://example.com --queries "how to,what is,why"
  geo scan-site https://example.com/sitemap.xml
  geo scan-site https://example.com --output results.csv --format csv
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Commands')
    
    # Scan command
    scan_parser = subparsers.add_parser('scan', help='Scan a single URL')
    scan_parser.add_argument('url', help='URL to scan')
    scan_parser.add_argument('--queries', '-q', help='Comma-separated list of queries')
    scan_parser.add_argument('--output', '-o', help='Output file path')
    scan_parser.add_argument('--format', '-f', choices=['json', 'csv'], 
                           default='json', help='Output format')
    
    # Scan-site command
    site_parser = subparsers.add_parser('scan-site', help='Scan multiple URLs from sitemap')
    site_parser.add_argument('sitemap', help='Sitemap URL or domain')
    site_parser.add_argument('--queries', '-q', help='Comma-separated list of queries')
    site_parser.add_argument('--output', '-o', help='Output file path')
    site_parser.add_argument('--format', '-f', choices=['json', 'csv'], 
                           default='json', help='Output format')
    site_parser.add_argument('--max-pages', '-m', type=int, default=10,
                           help='Maximum number of pages to scan')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    # Parse queries if provided
    queries = None
    if hasattr(args, 'queries') and args.queries:
        queries = [q.strip() for q in args.queries.split(',')]
    
    # Execute command
    if args.command == 'scan':
        scan_url(args.url, queries, args.output, args.format)
    elif args.command == 'scan-site':
        scan_site(args.sitemap, queries, args.output, args.format, args.max_pages)


if __name__ == '__main__':
    main()
