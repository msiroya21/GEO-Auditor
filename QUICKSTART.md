# GEO Auditor - Quick Start Guide

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/geo-auditor.git
cd geo-auditor

# Install dependencies
pip install -r requirements.txt
```

## Quick Usage

### 1. CLI - Scan a Single URL

```bash
python cli/geo.py scan https://example.com
```

### 2. CLI - Save Results

```bash
# Save as JSON
python cli/geo.py scan https://example.com --output results.json

# Save as CSV
python cli/geo.py scan https://example.com --output results.csv --format csv
```

### 3. CLI - Custom Queries

```bash
python cli/geo.py scan https://example.com \
  --queries "how to,what is,best practices"
```

### 4. CLI - Scan Entire Site

```bash
# From sitemap
python cli/geo.py scan-site https://example.com/sitemap.xml

# Auto-discover sitemap
python cli/geo.py scan-site https://example.com --max-pages 10
```

### 5. Streamlit Dashboard

```bash
streamlit run dashboard/app.py
```

Then open http://localhost:8501 in your browser

### 6. Python Library

```python
from geo_auditor import (
    crawl_url, extract_content, 
    compute_features, score_page
)

# Analyze a page
result = crawl_url("https://example.com")
content = extract_content(result['html'])
features = compute_features(content, content['text_content'])
score = score_page("https://example.com", content, features)

print(f"GEO Score: {score['geo_score']:.1f}/100")
```

## Score Interpretation

- 🟢 **80-100**: Excellent - Ready for generative engines
- 🟡 **60-79**: Good - Some improvements needed
- 🟠 **40-59**: Fair - Significant work required
- 🔴 **0-39**: Poor - Major optimization needed

## Common Use Cases

### Compare Competitors

```python
urls = [
    "https://yoursite.com",
    "https://competitor1.com", 
    "https://competitor2.com"
]

for url in urls:
    result = crawl_url(url)
    content = extract_content(result['html'])
    features = compute_features(content, content['text_content'])
    score = score_page(url, content, features)
    print(f"{url}: {score['geo_score']:.1f}")
```

### Track Improvements

```bash
# Run weekly
python cli/geo.py scan-site https://yoursite.com \
  --output weekly_$(date +%Y%m%d).json
```

### Focus on Specific Topics

```python
# Test with domain-specific queries
queries = [
    "how to deploy kubernetes",
    "kubernetes best practices",
    "troubleshoot kubernetes errors"
]

score = score_page(url, content, features, queries)
```

## Tips

1. **Run regularly**: Track your GEO score over time
2. **Start with high-priority suggestions**: Focus on 🔴 HIGH items first
3. **Test different queries**: Use queries relevant to your audience
4. **Compare pages**: Identify what works on high-scoring pages
5. **Act on structured data**: Adding JSON-LD has high impact

## Need Help?

- 📖 [Full Documentation](README.md)
- 🐛 [Report Issues](https://github.com/yourusername/geo-auditor/issues)
- 💬 [Discussions](https://github.com/yourusername/geo-auditor/discussions)
