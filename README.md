# GEO Auditor

**Assess your content's Generative Engine Optimization (GEO) readiness**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)

## What is GEO?

**Generative Engine Optimization (GEO)** is the practice of optimizing content to perform well in LLM-powered search engines and AI assistants (like ChatGPT, Perplexity, Bing Chat, etc.).

As users increasingly rely on AI to find and synthesize information, traditional SEO metrics are no longer sufficient. GEO focuses on:

- **Retrievability**: Can AI systems find and extract your content?
- **Structure**: Is your content organized for machine understanding?
- **Citeability**: Is your content worthy of citation by AI?
- **Readability**: Can AI easily parse and comprehend your text?
- **Metadata**: Do you provide clear signals about your content?

## What is GEO Auditor?

GEO Auditor is a **prototype-level, open-source tool** that helps you assess how well your web pages are optimized for generative engines.

### Key Features

✅ **Laptop-friendly**: Runs entirely on CPU, no GPU or cloud services required  
✅ **No API costs**: Uses local models (BM25 + MiniLM)  
✅ **Comprehensive scoring**: 5 sub-scores combined into overall GEO score (0-100)  
✅ **Rich visualizations**: Interactive charts and gauges (Plotly-powered)  
✅ **Actionable insights**: Specific suggestions for improvement  
✅ **Multiple interfaces**: CLI tool + Streamlit dashboard  
✅ **Batch processing**: Scan entire sitemaps with comparative analysis  

## Architecture

```
┌───────────────────────────────────────────────────────────┐
│                     GEO Auditor                          │
└───────────────────────────────────────────────────────────┘
           │                              │
     ┌─────┼────────────────────────┼─────┐
     │                              │     │
┌────┴────┐                    ┌────┴─────┐
│   CLI   │                    │ Streamlit │
│  Tool   │                    │ Dashboard │
└────┬────┘                    └────┬─────┘
     │                              │
     └─────┬────────────────────────┬─────┘
           │                              │
     ┌─────┴──────────────────────────────────────────────┐
     │              Core Library                      │
     │  ┌──────────────────────────────────────┐  │
     │  │ crawler.py  | extractor.py          │  │
     │  │ features.py | scoring.py            │  │
     │  │ suggestions.py | utils.py           │  │
     │  └──────────────────────────────────────┘  │
     └────────────────────────────────────────────────────┘
           │                              │
     ┌─────┼────────────────────────┼─────┐
     │                              │     │
┌────┴─────┐                  ┌────┴──────┐
│  BM25    │                  │  MiniLM   │
│ Keyword │                  │ Semantic │
└─────────┘                  └──────────┘
```

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Quick Install

```bash
# Clone the repository
git clone https://github.com/msiroya21/geo-auditor.git
cd geo-auditor

# Install dependencies
pip install -r requirements.txt

# Or install as a package
pip install -e .
```

### First Run

The first time you run GEO Auditor, it will download the MiniLM model (~80MB). This only happens once.

## Quick Start

### 1. Analyze a Single URL (CLI)

```bash
python cli/geo.py scan https://example.com
```

### 2. Use the Interactive Dashboard

```bash
streamlit run dashboard/app.py
```

Then open http://localhost:8501 and navigate to:
- **Analyze page**: Single URL with interactive visualizations
- **Batch page**: Multi-URL comparison and analytics

### 3. Analyze Multiple URLs (CLI)

```bash
# From a sitemap
python cli/geo.py scan-site https://example.com/sitemap.xml

# Auto-discover sitemap
python cli/geo.py scan-site https://example.com --max-pages 10
```

### 4. Export Results

```bash
# JSON format
python cli/geo.py scan https://example.com --output results.json

# CSV format
python cli/geo.py scan https://example.com --output results.csv --format csv
```

### 5. Use as a Python Library

```python
from geo_auditor import crawl_url, extract_content, compute_features, score_page

result = crawl_url("https://example.com")
content = extract_content(result['html'])
features = compute_features(content, content['text_content'])
score = score_page("https://example.com", content, features)

print(f"GEO Score: {score['geo_score']:.1f}/100")
```

## Detailed Usage

### CLI Tool

#### Scan a single URL

```bash
python cli/geo.py scan https://example.com
```

#### Save results to JSON

```bash
python cli/geo.py scan https://example.com --output results.json
```

#### Save results to CSV

```bash
python cli/geo.py scan https://example.com --output results.csv --format csv
```

#### Use custom queries

```bash
python cli/geo.py scan https://example.com --queries "how to start,what is,best practices"
```

#### Scan entire sitemap

```bash
python cli/geo.py scan-site https://example.com/sitemap.xml
```

#### Scan domain (auto-discover sitemap)

```bash
python cli/geo.py scan-site https://example.com --max-pages 20
```

### Streamlit Dashboard

The Streamlit dashboard provides an interactive, visual interface for analyzing your content's GEO performance.

```bash
streamlit run dashboard/app.py
```

Then open your browser to `http://localhost:8501`

#### Dashboard Features

**Single URL Analysis (`/Analyze`):**
- 🎯 **Overall GEO Score Gauge**: Speedometer-style visualization with color-coded performance zones
- 🕸️ **5-Dimension Spider Chart**: Radar chart showing Retrievability, Content Structure, Citeability, Readability, and Metadata scores
- 📊 **AI Retrieval Performance**: Compare BM25 (keyword matching) vs Semantic (AI understanding) scores
- 🔥 **GEO Feature Checklist**: Visual status indicators for 8 key optimization features (structured data, headings, FAQ schema, citations, lists, Q/A patterns, meta description, title tag)
- 💡 **Priority-Based Recommendations**: High/Medium/Low priority suggestions for improvement
- 📈 **Detailed Metrics Expander**: Deep dive into retrievability details, content metrics, and structure analysis

**Batch Analysis (`/Batch`):**
- 📈 **Summary Statistics**: Total URLs analyzed, success/failure rates, average GEO score
- 🎯 **Average GEO Score Gauge**: Aggregate performance across all URLs
- 🕸️ **Per-URL Spider Charts**: Individual radar charts for each analyzed URL (with smart dropdown for 3+ URLs)
- 🎯 **AI Retrieval Charts**: 
  - Grouped bar chart comparing BM25 vs Semantic scores across URLs
  - Scatter plot showing keyword-semantic clustering patterns with quadrant analysis
- 🔥 **Feature Presence Heatmap**: Color-coded matrix showing which GEO features are present across all URLs
- 📥 **Export Results**: Download analysis as CSV or JSON
- 📚 **Educational Expanders**: Detailed explanations of BM25, semantic matching, clustering patterns, and each GEO feature

### Python Library

```python
from geo_auditor import crawl_url, extract_content, compute_features, score_page

# Crawl a URL
result = crawl_url("https://example.com")

# Extract content
content = extract_content(result['html'])

# Compute features
features = compute_features(content, content['text_content'])

# Score the page
score = score_page("https://example.com", content, features)

print(f"GEO Score: {score['geo_score']}/100")
print(f"Sub-scores: {score['sub_scores']}")
```

## Scoring System

GEO Auditor computes an overall score (0-100) based on 5 sub-scores:

### Formula

```
GEO Score = 0.35 * Retrievability
          + 0.25 * Content Structure
          + 0.20 * Citeability
          + 0.10 * Readability
          + 0.10 * Metadata Quality
```

### Sub-Scores

#### 1. Retrievability (35%)
- **BM25 keyword matching**: Can search algorithms find relevant content?
- **Semantic similarity**: Does the content match query intent?
- Tests against default queries: `["what is this page about", "main topics", "key information"]`

#### 2. Content Structure (25%)
- **Heading hierarchy**: Proper use of H1, H2, H3 tags
- **Lists and steps**: Structured, scannable content
- **Q&A patterns**: FAQ-style content
- **JSON-LD**: Structured data for machines

#### 3. Citeability (20%)
- **Outbound links**: References to authoritative sources
- **Citation density**: Links per 1000 words
- **Answerable spans**: Short, quotable statements (5-20 words)

#### 4. Readability (10%)
- **Sentence length**: Average 15-20 words ideal
- **Short sentence ratio**: 40-60% of sentences should be ≤15 words

#### 5. Metadata Quality (10%)
- **Title tag**: 30-60 characters
- **Meta description**: 120-160 characters

### Score Interpretation

- 🟢 **80-100**: Excellent - Well optimized for generative engines
- 🟡 **60-79**: Good - Some optimization done, room for improvement
- 🟠 **40-59**: Fair - Needs significant optimization work
- 🔴 **0-39**: Poor - Major changes needed

## Examples

### Example 1: Basic Scan Output

```bash
$ python cli/geo.py scan https://example.com

============================================================
GEO AUDIT RESULTS
============================================================

URL: https://example.com
🎯 Overall GEO Score: 🟢 72.5/100

📊 Sub-Scores:
  Retrievability:     🟢 68.2/100
  Content Structure:  🟢 75.0/100
  Citeability:        🟡 65.0/100
  Readability:        🟢 80.0/100
  Metadata Quality:   🟢 70.0/100

💡 Suggestions: 3 recommendations
============================================================
```

### Example 2: Batch Analysis

Compare multiple URLs:

```python
from geo_auditor import crawl_url, extract_content, compute_features, score_page

urls = [
    "https://yoursite.com/page1",
    "https://competitor.com/page1",
]

for url in urls:
    result = crawl_url(url)
    content = extract_content(result['html'])
    features = compute_features(content, content['text_content'])
    score = score_page(url, content, features)
    print(f"{url}: {score['geo_score']:.1f}/100")
```

### Example 3: Custom Queries

Test with domain-specific queries:

```bash
python cli/geo.py scan https://example.com \
  --queries "how to deploy kubernetes,k8s best practices,troubleshoot pods"
```

### Example 4: Export to CSV

```bash
python cli/geo.py scan-site https://example.com/sitemap.xml \
  --output site_audit.csv \
  --format csv \
  --max-pages 20
```

## Project Structure

```
geo-auditor/
├── geo_auditor/          # Core library
│   ├── __init__.py
│   ├── crawler.py        # Web crawler
│   ├── extractor.py      # Content extraction
│   ├── features.py       # Feature computation
│   ├── scoring.py        # GEO scoring logic (BM25 + MiniLM)
│   ├── suggestions.py    # Improvement suggestions
│   └── utils.py          # Utility functions
│
├── cli/                  # Command-line interface
│   └── geo.py            # CLI entry point
│
├── dashboard/            # Streamlit dashboard
│   ├── app.py            # Main dashboard (landing page)
│   └── pages/
│       ├── 1_Analyze.py  # Single URL analysis with visualizations
│       └── 2_Batch.py    # Batch analysis with comparative charts
│
├── backend/              # [WIP] FastAPI server (not currently active)
├── frontend/             # [WIP] React frontend (not currently active)
│
├── tests/                # Unit tests
│   ├── test_crawler.py
│   ├── test_extractor.py
│   └── test_scoring.py
│
├── examples/             # Example notebooks
│   └── demo_notebook.ipynb
│
├── README.md             # This file
├── requirements.txt      # Python dependencies (incl. plotly)
├── setup.py              # Package setup
├── LICENSE               # MIT license
├── CONTRIBUTING.md       # Contribution guidelines
└── ARCHITECTURE.md       # Technical architecture details
```

## Contributing

We welcome contributions! This is a prototype project designed for collaboration.

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

### Areas for Contribution

- 🐛 Bug fixes and improvements
- 📊 New scoring metrics
- 📈 Better visualization and UX enhancements
- 📝 Documentation improvements
- ✨ Feature enhancements (JS rendering, authentication, etc.)
- 🧪 Testing and validation
- 🌐 Internationalization/localization
- 🔌 API integrations (Google Analytics, Search Console, etc.)

## Limitations (Prototype)

This is a **prototype-level tool** with intentional limitations:

⚠️ Not designed for production scale  
⚠️ No multi-threading or async crawling  
⚠️ Simple scoring heuristics (not ML-based)  
⚠️ No JavaScript rendering  
⚠️ No authentication support  
⚠️ CPU-only (no GPU acceleration)  

These are **intentional design choices** to keep the tool simple, accessible, and easy to extend.

## Roadmap

- [ ] JavaScript rendering support (Playwright/Selenium)
- [ ] More sophisticated ML scoring models
- [ ] Competitive analysis (compare multiple sites side-by-side)
- [ ] Historical tracking (monitor GEO score over time)
- [ ] Integration with Google Analytics and Search Console
- [ ] Chrome extension for on-page analysis
- [ ] REST API endpoint support
- [ ] PDF report generation
- [ ] White-label dashboard customization
- [ ] Multi-language content analysis

## Research & Citation

If you use GEO Auditor in research, please cite:

```bibtex
@software{geo_auditor,
  title={GEO Auditor: A Tool for Assessing Generative Engine Optimization},
  author={GEO Auditor Contributors},
  year={2025},
  url={https://github.com/msiroya21/geo-auditor}
}
```

## License

MIT License - see [LICENSE](LICENSE) file for details.

## Acknowledgments

- BM25 implementation: [rank-bm25](https://github.com/dorianbrown/rank_bm25)
- Embeddings: [sentence-transformers](https://www.sbert.net/)
- Inspired by research on GEO and LLM-powered search

## Support

-  [Report bugs](https://github.com/msiroya21/geo-auditor/issues)
-  [Request features](https://github.com/msiroya21/geo-auditor/issues)
-  [Discussions](https://github.com/msiroya21/geo-auditor/discussions)

---

