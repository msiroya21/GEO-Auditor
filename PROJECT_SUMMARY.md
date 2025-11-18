# GEO Auditor - Project Summary

## What is This?

**GEO Auditor** is an open-source prototype tool that helps you assess how well your web content is optimized for Generative Engine Optimization (GEO) - the practice of making content discoverable and usable by AI-powered search engines and assistants like ChatGPT, Perplexity, and Bing Chat.

## Why Does It Matter?

As more people use AI to find information, traditional SEO metrics aren't enough. GEO focuses on:
- Can AI find your content? (Retrievability)
- Can AI understand your structure? (Content Structure)
- Is your content worthy of citation? (Citeability)
- Can AI parse your text easily? (Readability)
- Do you provide clear signals? (Metadata)

## What Does It Do?

GEO Auditor scans web pages and gives you a **GEO Score (0-100)** with:
- 5 detailed sub-scores
- Specific suggestions for improvement
- Priority levels (HIGH/MEDIUM/LOW)

## How It Works

```
Input URL → Crawl → Extract Content → Compute Features → Score → Suggestions
```

**Scoring uses**:
- **BM25**: Keyword-based retrieval simulation
- **MiniLM**: Semantic similarity (AI understanding)
- **Heuristics**: Rule-based quality metrics

## Project Structure

```
geo-auditor/
├── geo_auditor/          # Core Python library
│   ├── crawler.py        # Fetch web pages
│   ├── extractor.py      # Parse HTML content
│   ├── features.py       # Compute metrics
│   ├── scoring.py        # Calculate GEO scores
│   ├── suggestions.py    # Generate recommendations
│   └── utils.py          # Helper functions
│
├── cli/                  # Command-line interface
│   └── geo.py            # CLI entry point
│
├── dashboard/            # Streamlit web UI
│   └── app.py            # Dashboard app
│
├── tests/                # Test suite
├── examples/             # Jupyter notebook demo
└── docs/                 # Documentation
```

## Key Features

### ✅ What Works

1. **CLI Tool**: Command-line scanning with multiple output formats
2. **Streamlit Dashboard**: Interactive web interface
3. **Python Library**: Use in your own scripts
4. **Batch Processing**: Scan entire sitemaps
5. **Custom Queries**: Test with your own search queries
6. **Offline Operation**: No API keys or cloud services needed
7. **Laptop-Friendly**: Runs on CPU, no GPU required

### ⚠️ Intentional Limitations (Prototype)

1. **Sequential processing**: One page at a time
2. **No JavaScript rendering**: Static HTML only
3. **Simple scoring**: Rule-based, not ML-trained
4. **No authentication**: Public pages only
5. **No caching**: Fetches fresh each time
6. **Limited scale**: Best for < 50 pages

These limitations are **by design** to keep the tool simple, understandable, and easy to extend.

## Use Cases

### 1. Content Audit
```bash
python cli/geo.py scan https://your-blog-post.com
```

### 2. Competitive Analysis
Scan your competitors' pages and compare scores.

### 3. Pre-Publication Check
Test content before publishing to ensure GEO readiness.

### 4. Batch Site Audit
```bash
python cli/geo.py scan-site https://yoursite.com/sitemap.xml --output audit.csv
```

### 5. Custom Research
Use the Python library to build your own analysis tools.

## Getting Started

### Quick Install

```bash
git clone https://github.com/yourusername/geo-auditor.git
cd geo-auditor
pip install -r requirements.txt
```

### Quick Test

```bash
# CLI
python cli/geo.py scan https://example.com

# Dashboard
streamlit run dashboard/app.py
```

See [QUICKSTART.md](QUICKSTART.md) for more details.

## Technical Stack

- **Language**: Python 3.8+
- **Web Scraping**: requests, BeautifulSoup4
- **Retrieval**: rank-bm25 (BM25 algorithm)
- **Embeddings**: sentence-transformers (MiniLM)
- **Dashboard**: Streamlit
- **Data**: pandas, numpy

**No external services required!**

## Project Goals

### Primary Goals ✅

1. **Educational**: Demonstrate GEO assessment principles
2. **Open Source**: Enable community collaboration
3. **Accessible**: Run on any laptop, no costs
4. **Modular**: Easy to understand and extend
5. **Practical**: Generate actionable insights

### Non-Goals ⛔

1. **Production deployment**: Not designed for scale
2. **Real-time monitoring**: Not a SaaS platform
3. **Complete automation**: Human judgment still needed
4. **Universal accuracy**: Heuristics, not ground truth

## Contributing

We welcome contributions! Areas where we need help:

- 🐛 Bug fixes
- 📊 Better visualizations
- 🧪 More tests
- 📝 Documentation improvements
- ✨ New scoring metrics
- 🔧 Performance optimizations

See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## Documentation

- **README.md**: Full documentation
- **QUICKSTART.md**: Get up and running fast
- **ARCHITECTURE.md**: System design details
- **CONTRIBUTING.md**: How to contribute
- **CHANGELOG.md**: Version history
- **examples/demo_notebook.ipynb**: Interactive examples

## Roadmap

### Short Term (v0.2)
- [ ] JavaScript rendering (Playwright)
- [ ] Async crawling
- [ ] Better error handling
- [ ] More comprehensive tests

### Medium Term (v0.3-0.5)
- [ ] Historical tracking
- [ ] Competitive analysis UI
- [ ] Custom scoring profiles
- [ ] Export reports (PDF)

### Long Term (v1.0+)
- [ ] ML-based scoring
- [ ] Chrome extension
- [ ] API server
- [ ] Real-time monitoring

## Research Context

This project is inspired by research on:
- Generative Engine Optimization (GEO)
- LLM-powered search behavior
- Content retrievability for AI systems
- Information synthesis by language models

**Not peer-reviewed**. This is an experimental tool based on current understanding of generative search engines.

## License

MIT License - see [LICENSE](LICENSE)

You're free to:
- ✅ Use commercially
- ✅ Modify
- ✅ Distribute
- ✅ Use privately

Just include the license and copyright notice.

## Community

- **Issues**: [GitHub Issues](https://github.com/yourusername/geo-auditor/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/geo-auditor/discussions)
- **Pull Requests**: Always welcome!

## Acknowledgments

Built with:
- [rank-bm25](https://github.com/dorianbrown/rank_bm25) for BM25 implementation
- [sentence-transformers](https://www.sbert.net/) for semantic embeddings
- [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) for HTML parsing
- [Streamlit](https://streamlit.io/) for the dashboard

## FAQ

### Q: Is this production-ready?
**A**: No, it's a prototype. Use for research, education, and experimentation.

### Q: How accurate are the scores?
**A**: Scores are heuristic-based estimates. Use as guidance, not absolute truth.

### Q: Can I use this commercially?
**A**: Yes, MIT license allows commercial use.

### Q: Does it work offline?
**A**: Yes, after downloading the MiniLM model once.

### Q: Can it handle JavaScript-heavy sites?
**A**: No, not in v0.1. JS rendering planned for future versions.

### Q: How does it compare to SEO tools?
**A**: Different focus. SEO tools optimize for traditional search; GEO tools optimize for AI-powered search.

## Citation

If you use GEO Auditor in research:

```bibtex
@software{geo_auditor,
  title={GEO Auditor: A Tool for Assessing Generative Engine Optimization},
  author={GEO Auditor Contributors},
  year={2025},
  url={https://github.com/yourusername/geo-auditor}
}
```

## Contact

- GitHub: [yourusername/geo-auditor](https://github.com/yourusername/geo-auditor)
- Issues: Submit via GitHub Issues

---

**Built with ❤️ for the open-source community**

Version 0.1.0 | January 2025
