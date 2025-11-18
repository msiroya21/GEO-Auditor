"""Web crawler module for fetching page content."""

import requests
from typing import Optional, List, Dict
from urllib.parse import urljoin, urlparse
import time
import xml.etree.ElementTree as ET


DEFAULT_HEADERS = {
    'User-Agent': 'GEO-Auditor/0.1.0 (Educational Tool)'
}


def crawl_url(url: str, timeout: int = 10) -> Dict[str, any]:
    """Fetch HTML content from a URL.
    
    Args:
        url: The URL to crawl
        timeout: Request timeout in seconds
        
    Returns:
        Dictionary containing:
            - url: The fetched URL
            - html: Raw HTML content
            - status_code: HTTP status code
            - error: Error message if any
    """
    result = {
        'url': url,
        'html': None,
        'status_code': None,
        'error': None
    }
    
    try:
        response = requests.get(url, headers=DEFAULT_HEADERS, timeout=timeout)
        result['status_code'] = response.status_code
        
        if response.status_code == 200:
            result['html'] = response.text
        else:
            result['error'] = f"HTTP {response.status_code}"
            
    except requests.exceptions.Timeout:
        result['error'] = "Request timeout"
    except requests.exceptions.RequestException as e:
        result['error'] = f"Request failed: {str(e)}"
    except Exception as e:
        result['error'] = f"Unexpected error: {str(e)}"
    
    return result


def crawl_sitemap(sitemap_url: str, max_urls: int = 50) -> List[str]:
    """Extract URLs from a sitemap XML.
    
    Args:
        sitemap_url: URL to the sitemap.xml file
        max_urls: Maximum number of URLs to extract
        
    Returns:
        List of URLs found in the sitemap
    """
    urls = []
    
    try:
        response = requests.get(sitemap_url, headers=DEFAULT_HEADERS, timeout=10)
        
        if response.status_code == 200:
            root = ET.fromstring(response.content)
            
            # Handle sitemap namespace
            namespace = {'ns': 'http://www.sitemaps.org/schemas/sitemap/0.9'}
            
            # Extract URLs from <loc> tags
            for loc in root.findall('.//ns:loc', namespace):
                if len(urls) >= max_urls:
                    break
                urls.append(loc.text)
            
            # If no namespace, try without it
            if not urls:
                for loc in root.findall('.//loc'):
                    if len(urls) >= max_urls:
                        break
                    urls.append(loc.text)
                    
    except Exception as e:
        print(f"Error parsing sitemap: {str(e)}")
    
    return urls


def discover_sitemap(domain: str) -> Optional[str]:
    """Try to discover sitemap URL for a domain.
    
    Args:
        domain: Domain to check (e.g., 'https://example.com')
        
    Returns:
        Sitemap URL if found, None otherwise
    """
    common_paths = [
        '/sitemap.xml',
        '/sitemap_index.xml',
        '/sitemap1.xml',
    ]
    
    for path in common_paths:
        sitemap_url = urljoin(domain, path)
        try:
            response = requests.head(sitemap_url, headers=DEFAULT_HEADERS, timeout=5)
            if response.status_code == 200:
                return sitemap_url
        except:
            continue
    
    return None
