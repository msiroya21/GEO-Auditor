# GEO Auditor - Live Demo

This document shows real examples of using GEO Auditor.

## Example 1: Basic URL Scan

```bash
$ python cli/geo.py scan https://example.com

Scanning https://example.com...
Extracting content...
Computing features...
Scoring page...
Generating suggestions...

============================================================
GEO AUDIT RESULTS
============================================================

URL: https://example.com

🎯 Overall GEO Score: 🔴 28.8/100

📊 Sub-Scores:
  Retrievability:     🔴 23.1/100
  Content Structure:  🔴 15.0/100
  Citeability:        🟠 50.0/100
  Readability:        🟠 40.0/100
  Metadata Quality:   🔴 30.0/100

💡 Suggestions for Improvement:

  1. 🔴 [Retrievability]
     Improve keyword relevance by adding clear topic-focused content 
     that matches common search queries.

  2. 🔴 [Content Structure]
     Add JSON-LD structured data (Schema.org) to help engines 
     understand your content.

  3. 🔴 [Citeability]
     Include more short, direct statements that can be easily 
     quoted or cited (5-20 word sentences).

  4. 🔴 [Metadata]
     Add a meta description (120-160 characters) summarizing 
     the page content.

  5. 🟡 [Content Structure]
     Add more H2 subheadings to organize content into clear sections.

============================================================
```

## Example 2: Export to JSON

```bash
$ python cli/geo.py scan https://example.com --output results.json

# Creates results.json with full details
```

**results.json** (excerpt):
```json
{
  "url": "https://example.com",
  "geo_score": 28.84,
  "sub_scores": {
    "retrievability": 23.1,
    "content_structure": 15,
    "citeability": 50,
    "readability": 40,
    "metadata_quality": 30
  },
  "retrievability_details": {
    "score": 23.1,
    "bm25_scores": [0.693, 0.0, 0.0],
    "semantic_scores": [0.108, 0.064, 0.059]
  }
}
```

## Example 3: Custom Queries

```bash
$ python cli/geo.py scan https://example.com \
    --queries "how to deploy,best practices,troubleshooting"
```

Test with domain-specific queries relevant to your content.

## Example 4: Batch Site Scan

```bash
$ python cli/geo.py scan-site https://example.com/sitemap.xml \
    --max-pages 10 \
    --output site_audit.csv \
    --format csv

Discovering URLs from https://example.com/sitemap.xml...

[1/10] Scanning https://example.com/page1...
  ✓ GEO Score: 🟡 65.3/100

[2/10] Scanning https://example.com/page2...
  ✓ GEO Score: 🔴 42.1/100

...

============================================================
SUMMARY
============================================================

Scanned: 10 pages
Average GEO Score: 🟡 58.7/100

Top Pages:
  1. 🟡 72.4 - https://example.com/best-page
  2. 🟡 68.9 - https://example.com/good-page
  3. 🟡 65.3 - https://example.com/page1
============================================================

Results saved to site_audit.csv
```

**site_audit.csv**:
```csv
url,geo_score,retrievability,content_structure,citeability,readability,metadata_quality
https://example.com/page1,65.3,70.2,68.0,55.0,62.0,70.0
https://example.com/page2,42.1,35.5,40.0,45.0,50.0,55.0
...
```

## Example 5: Python Library Usage

```python
from geo_auditor import (
    crawl_url, 
    extract_content, 
    compute_features, 
    score_page,
    generate_suggestions
)

# Scan a page
url = "https://example.com"
result = crawl_url(url)

if not result['error']:
    # Extract and analyze
    content = extract_content(result['html'])
    features = compute_features(content, content['text_content'])
    score = score_page(url, content, features)
    suggestions = generate_suggestions(features, score['sub_scores'])
    
    # Display results
    print(f"GEO Score: {score['geo_score']:.1f}/100")
    print(f"\nSub-Scores:")
    for name, value in score['sub_scores'].items():
        print(f"  {name}: {value:.1f}")
    
    print(f"\nTop 3 Suggestions:")
    for i, sugg in enumerate(suggestions[:3], 1):
        print(f"{i}. [{sugg['priority']}] {sugg['suggestion']}")
```

**Output**:
```
GEO Score: 28.8/100

Sub-Scores:
  retrievability: 23.1
  content_structure: 15.0
  citeability: 50.0
  readability: 40.0
  metadata_quality: 30.0

Top 3 Suggestions:
1. [HIGH] Improve keyword relevance...
2. [HIGH] Add JSON-LD structured data...
3. [HIGH] Include more short, direct statements...
```

## Example 6: Streamlit Dashboard

```bash
$ streamlit run dashboard/app.py

  You can now view your Streamlit app in your browser.
  Local URL: http://localhost:8501
```

**Features**:
- Enter URL in web interface
- See interactive visualizations
- View all sub-scores
- Get prioritized suggestions
- Batch analyze multiple URLs
- Download results as CSV

## Real-World Use Cases

### Use Case 1: Content Pre-Publication Check

Before publishing a blog post:

```bash
python cli/geo.py scan https://staging.yourblog.com/new-post
```

Review score and implement HIGH priority suggestions before going live.

### Use Case 2: Competitive Analysis

Compare your content against competitors:

```python
competitors = [
    "https://yoursite.com/topic",
    "https://competitor1.com/topic",
    "https://competitor2.com/topic"
]

for url in competitors:
    result = crawl_url(url)
    content = extract_content(result['html'])
    features = compute_features(content, content['text_content'])
    score = score_page(url, content, features)
    
    print(f"{url}: {score['geo_score']:.1f}")
```

### Use Case 3: Weekly Site Audit

Set up a weekly cron job:

```bash
#!/bin/bash
# weekly-audit.sh

DATE=$(date +%Y%m%d)
python cli/geo.py scan-site https://yoursite.com/sitemap.xml \
    --output "audits/audit_${DATE}.json" \
    --max-pages 50

echo "Weekly audit complete: audit_${DATE}.json"
```

Track improvements over time by comparing weekly reports.

### Use Case 4: A/B Testing Content

Test two versions of content:

```python
version_a = "https://yoursite.com/page?version=a"
version_b = "https://yoursite.com/page?version=b"

# Score both versions
score_a = score_page(version_a, ...)
score_b = score_page(version_b, ...)

print(f"Version A: {score_a['geo_score']}")
print(f"Version B: {score_b['geo_score']}")
print(f"Winner: {'A' if score_a > score_b else 'B'}")
```

## Tips for Best Results

1. **Focus on High Priority**: Address 🔴 HIGH items first
2. **Test Regularly**: Run weekly audits to track progress
3. **Use Custom Queries**: Test with queries your audience uses
4. **Compare Competitors**: Learn from high-scoring pages
5. **Iterate**: Make changes, rescan, repeat

## Common Score Ranges

- **80-100** 🟢: Excellent - Content is GEO-optimized
- **60-79** 🟡: Good - Minor improvements needed
- **40-59** 🟠: Fair - Significant work required
- **0-39** 🔴: Poor - Major optimization needed

## What Affects Scores Most?

**High Impact**:
1. Adding JSON-LD structured data (+20-30 points)
2. Improving heading structure (+15-25 points)
3. Adding answerable content spans (+10-20 points)
4. Optimizing meta description (+10-15 points)

**Medium Impact**:
1. Adding internal/external links (+5-15 points)
2. Improving sentence length (+5-10 points)
3. Adding lists and steps (+5-10 points)

**Lower Impact**:
1. Minor title adjustments (+0-5 points)
2. Small text edits (+0-5 points)

## Interpreting Results

### Good Signs ✅
- H1 count: exactly 1
- H2 count: 3-8
- Word count: 500-2000
- Sentence length: 15-20 words avg
- Has JSON-LD: Yes
- Outbound links: 5-15
- Meta description: 120-160 chars

### Warning Signs ⚠️
- No H1 or multiple H1s
- No H2 subheadings
- Very short content (<300 words)
- Very long sentences (>30 words avg)
- No structured data
- No outbound references
- Missing meta description

---

**Ready to optimize your content for generative engines?**

Start with: `python cli/geo.py scan YOUR_URL`
