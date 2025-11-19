# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] - 19-11-2025

### Added
- Initial prototype release
- Core library modules:
  - `crawler.py`: Web crawling and sitemap parsing
  - `extractor.py`: HTML content extraction
  - `features.py`: Feature computation
  - `scoring.py`: GEO score calculation with BM25 and MiniLM
  - `suggestions.py`: Improvement recommendations
  - `utils.py`: Helper functions for I/O and formatting
- CLI tool (`cli/geo.py`):
  - `scan` command for single URL analysis
  - `scan-site` command for sitemap scanning
  - JSON and CSV output formats
  - Custom query support
- Streamlit dashboard (`dashboard/app.py`):
  - Single URL scanning interface with rich visualizations
  - Batch URL analysis with comparative charts
  - Interactive visualizations:
    - Overall GEO Score Gauge (speedometer)
    - 5-Dimension Spider Chart (radar chart for sub-scores)
    - AI Retrieval Performance Comparison (BM25 vs Semantic)
    - GEO Feature Checklist with detailed descriptions
    - Batch scatter plot with quadrant analysis
  - Score breakdowns and suggestions
  - Educational expanders explaining retrieval concepts
- Comprehensive scoring system:
  - Retrievability (35% weight)
  - Content Structure (25% weight)
  - Citeability (20% weight)
  - Readability (10% weight)
  - Metadata Quality (10% weight)
- Default query set for out-of-the-box functionality
- Test suite with 15 unit tests
- Documentation:
  - README.md with installation and usage
  - QUICKSTART.md for rapid onboarding
  - ARCHITECTURE.md with system design details
  - CONTRIBUTING.md with contribution guidelines
  - CODE_OF_CONDUCT.md
  - Example Jupyter notebook
- MIT License
- Python package setup (`setup.py`)

### Features
- BM25-based keyword retrieval scoring
- Semantic similarity using MiniLM embeddings
- JSON-LD structured data detection
- Q&A pattern recognition
- List and step-by-step content detection
- Answerable span extraction (5-20 word sentences)
- Citation density calculation
- Readability metrics (sentence length analysis)
- Metadata quality assessment
- Priority-based suggestions (HIGH/MEDIUM/LOW)
- Sitemap auto-discovery
- Console output with color-coded scores
- Progress indicators
- Error handling and timeout support

### Dependencies
- requests >= 2.31.0
- beautifulsoup4 >= 4.12.0
- rank-bm25 >= 0.2.2
- sentence-transformers >= 2.2.0
- numpy >= 1.24.0
- streamlit >= 1.28.0
- pandas >= 2.0.0
- plotly >= 5.24.0
- pytest >= 7.4.0

### Technical Details
- Python 3.8+ required
- CPU-only operation (no GPU needed)
- Laptop-friendly (~500MB memory usage)
- No external API dependencies
- Fully offline after initial model download

### Known Limitations
- Sequential processing (no async/parallel crawling)
- No JavaScript rendering
- No authentication support
- Simple heuristic-based scoring (no ML training)
- Limited to 50 URLs per sitemap scan
- No caching mechanism
- Prototype-level error handling

## [Unreleased]

### Planned
- JavaScript rendering with Playwright
- Async crawling support
- Historical tracking
- Competitive analysis features
- More sophisticated ML-based scoring
- Chrome extension
- API endpoint support
- Progress callbacks
- Enhanced caching
- More comprehensive test coverage

---

## Release Notes

### Version 0.1.0 - Initial Prototype

This is the initial prototype release of GEO Auditor, designed for:
- Educational purposes
- Research and experimentation
- Blog post demonstrations
- Open-source collaboration

**Not for production use**. This is a proof-of-concept tool to demonstrate
GEO assessment principles and provide a foundation for community development.

#### What Works Well
- Single page analysis
- Small sitemap scanning (< 50 pages)
- Local development and testing
- Educational demonstrations

#### What Needs Improvement
- Scalability for large sites
- Async processing
- Error recovery
- More sophisticated scoring algorithms
- Real-world validation

We welcome contributions! See CONTRIBUTING.md for details.
