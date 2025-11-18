# GEO Auditor Architecture

## Overview

GEO Auditor is a modular Python tool for assessing web content's readiness for Generative Engine Optimization (GEO).

## System Architecture

```
┌────────────────────────────────────────────────────────────────┐
│                        USER INTERFACES                          │
├────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌─────────────────┐         ┌──────────────────────┐         │
│  │   CLI Tool      │         │  Streamlit Dashboard │         │
│  │  (geo.py)       │         │    (app.py)          │         │
│  └────────┬────────┘         └──────────┬───────────┘         │
│           │                              │                      │
└───────────┼──────────────────────────────┼─────────────────────┘
            │                              │
            └──────────┬───────────────────┘
                       │
            ┌──────────▼──────────────────────────────────────┐
            │         CORE LIBRARY (geo_auditor/)             │
            ├─────────────────────────────────────────────────┤
            │                                                  │
            │  ┌──────────────────────────────────────────┐  │
            │  │  1. CRAWLER (crawler.py)                 │  │
            │  │     - HTTP requests                      │  │
            │  │     - Sitemap parsing                    │  │
            │  │     - URL discovery                      │  │
            │  └──────────────┬───────────────────────────┘  │
            │                 │                               │
            │  ┌──────────────▼───────────────────────────┐  │
            │  │  2. EXTRACTOR (extractor.py)             │  │
            │  │     - HTML parsing (BeautifulSoup)       │  │
            │  │     - Content structure extraction       │  │
            │  │     - Metadata extraction                │  │
            │  │     - Pattern detection                  │  │
            │  └──────────────┬───────────────────────────┘  │
            │                 │                               │
            │  ┌──────────────▼───────────────────────────┐  │
            │  │  3. FEATURES (features.py)               │  │
            │  │     - Heading analysis                   │  │
            │  │     - Readability metrics                │  │
            │  │     - Citation density                   │  │
            │  │     - Answerable span extraction         │  │
            │  └──────────────┬───────────────────────────┘  │
            │                 │                               │
            │  ┌──────────────▼───────────────────────────┐  │
            │  │  4. SCORING (scoring.py)                 │  │
            │  │     ┌─────────────┐  ┌────────────────┐ │  │
            │  │     │    BM25     │  │    MiniLM      │ │  │
            │  │     │  Keyword    │  │   Semantic     │ │  │
            │  │     │  Matching   │  │  Similarity    │ │  │
            │  │     └──────┬──────┘  └───────┬────────┘ │  │
            │  │            └─────────┬────────┘          │  │
            │  │                      │                   │  │
            │  │         ┌────────────▼──────────────┐   │  │
            │  │         │  Retrievability Score    │   │  │
            │  │         └──────────────────────────┘   │  │
            │  │                                         │  │
            │  │         Sub-Score Computation:          │  │
            │  │         - Content Structure             │  │
            │  │         - Citeability                   │  │
            │  │         - Readability                   │  │
            │  │         - Metadata Quality              │  │
            │  │                                         │  │
            │  │         GEO Score = Weighted Sum        │  │
            │  └──────────────┬───────────────────────────┘  │
            │                 │                               │
            │  ┌──────────────▼───────────────────────────┐  │
            │  │  5. SUGGESTIONS (suggestions.py)         │  │
            │  │     - Rule-based recommendations         │  │
            │  │     - Priority assignment                │  │
            │  │     - Actionable insights                │  │
            │  └──────────────────────────────────────────┘  │
            │                                                  │
            └──────────────────────────────────────────────────┘
```

## Data Flow

```
URL Input
   │
   ▼
┌──────────────┐
│  1. Crawl    │ → Fetches HTML content
└──────┬───────┘
       │
       ▼
┌──────────────┐
│  2. Extract  │ → Parses HTML, extracts:
└──────┬───────┘   - Title, meta tags
       │           - Headings (H1-H6)
       │           - Text content
       │           - Links
       │           - Structured data (JSON-LD)
       │           - Patterns (Q&A, lists, steps)
       │
       ▼
┌──────────────┐
│ 3. Features  │ → Computes:
└──────┬───────┘   - Word count
       │           - Sentence metrics
       │           - Citation density
       │           - Answerable spans
       │
       ▼
┌──────────────┐
│  4. Score    │ → Calculates:
└──────┬───────┘   - Retrievability (BM25 + MiniLM)
       │           - 5 sub-scores
       │           - Overall GEO score (0-100)
       │
       ▼
┌──────────────┐
│ 5. Suggest   │ → Generates:
└──────┬───────┘   - Prioritized improvements
       │           - Actionable recommendations
       │
       ▼
   Results
   (JSON/CSV/Display)
```

## Module Details

### 1. Crawler Module (`crawler.py`)

**Purpose**: Fetch web page content

**Functions**:
- `crawl_url(url)`: Fetch single URL
- `crawl_sitemap(url)`: Parse sitemap XML
- `discover_sitemap(domain)`: Auto-discover sitemap

**Dependencies**: `requests`, `xml.etree.ElementTree`

**Output**: Dictionary with HTML and metadata

### 2. Extractor Module (`extractor.py`)

**Purpose**: Parse HTML and extract structured content

**Functions**:
- `extract_content(html)`: Main extraction function
- Helper functions for specific elements

**Dependencies**: `BeautifulSoup4`

**Key Extractions**:
- **Title**: From `<title>` or `<h1>`
- **Meta description**: From `<meta name="description">`
- **Headings**: All H1-H6 tags, organized by level
- **Text content**: Main body text (cleaned)
- **Links**: All external links (`<a href>`)
- **JSON-LD**: Structured data scripts
- **Patterns**: Q&A sections, lists, step-by-step content

### 3. Features Module (`features.py`)

**Purpose**: Compute quantitative features from content

**Functions**:
- `compute_features(content, text)`: Main computation
- Helper functions for specific metrics

**Computed Features**:
- **Structure**: Heading counts, title/meta lengths
- **Readability**: Avg sentence length, short sentence ratio
- **Citeability**: Link count, citation density, answerable spans
- **Content patterns**: Lists, steps, Q&A presence

### 4. Scoring Module (`scoring.py`)

**Purpose**: Calculate GEO readiness scores

**Functions**:
- `score_page()`: Comprehensive page scoring
- `compute_geo_score()`: Weighted score aggregation
- Private scoring functions for each dimension

**Scoring Components**:

#### Retrievability (35% weight)
- **BM25 scoring**: Keyword-based retrieval
- **Semantic similarity**: MiniLM embeddings
- **Query matching**: Tests against default/custom queries

#### Content Structure (25% weight)
- Heading hierarchy quality
- Presence of lists/steps
- Q&A patterns
- JSON-LD structured data

#### Citeability (20% weight)
- Outbound link count
- Citation density (links per 1000 words)
- Answerable spans (5-20 word statements)

#### Readability (10% weight)
- Average sentence length (optimal: 15-20 words)
- Short sentence ratio (optimal: 40-60%)

#### Metadata Quality (10% weight)
- Title presence and length (optimal: 30-60 chars)
- Meta description presence and length (optimal: 120-160 chars)

**Models Used**:
- **BM25**: `rank-bm25` library (pure Python)
- **MiniLM**: `all-MiniLM-L6-v2` via `sentence-transformers`

### 5. Suggestions Module (`suggestions.py`)

**Purpose**: Generate actionable improvement recommendations

**Functions**:
- `generate_suggestions(features, sub_scores)`: Main function

**Logic**:
- Rule-based recommendations
- Priority levels: HIGH, MEDIUM, LOW
- Category-specific advice
- Sorted by priority

## Scoring Formula

```python
GEO Score = (
    0.35 * Retrievability +
    0.25 * Content_Structure +
    0.20 * Citeability +
    0.10 * Readability +
    0.10 * Metadata_Quality
)
```

Each sub-score ranges from 0 to 100.

## Design Principles

### 1. Modularity
Each module has a single, clear responsibility and can be used independently.

### 2. Simplicity
No complex frameworks or infrastructure. Pure Python, minimal dependencies.

### 3. Extensibility
Easy to:
- Add new scoring metrics
- Integrate new retrieval methods
- Customize suggestion rules
- Add new output formats

### 4. Laptop-Friendly
- CPU-only operation
- No cloud services required
- No API costs
- Reasonable memory usage (~500MB with MiniLM loaded)

### 5. Zero External Services
- No LLM APIs
- No vector databases
- No authentication services
- Works completely offline (after model download)

## Performance Characteristics

- **Single page scan**: 5-15 seconds
- **Sitemap scan (10 pages)**: 1-2 minutes
- **Memory usage**: ~500MB
- **Model size**: ~80MB (MiniLM, downloaded once)
- **Concurrency**: Sequential (prototype limitation)

## Extension Points

### Easy to Add
1. **New scoring metrics**: Add to `features.py` and `scoring.py`
2. **Custom queries**: Pass to `score_page()`
3. **Output formats**: Add to `utils.py`
4. **New suggestions**: Add rules to `suggestions.py`

### Medium Difficulty
1. **JavaScript rendering**: Replace `requests` with Playwright/Selenium
2. **Async crawling**: Add `aiohttp` support
3. **Progress tracking**: Add callback system
4. **Caching**: Add Redis/file-based cache

### Harder to Add (Architectural Changes)
1. **ML-based scoring**: Replace rule-based with trained models
2. **Real-time monitoring**: Add database and scheduling
3. **API server**: Wrap in FastAPI/Flask
4. **Distributed crawling**: Add task queue (Celery)

## Testing Strategy

- **Unit tests**: Individual module functions
- **Integration tests**: Full pipeline
- **Example sites**: `example.com` for basic tests
- **Fixtures**: Sample HTML in test files

## Deployment Considerations

This is a **prototype tool** meant for:
- Local development
- Research experiments
- Blog post demonstrations
- Educational purposes

**NOT designed for**:
- Production web services
- High-volume crawling
- Real-time monitoring
- Enterprise deployment

## Future Architecture Ideas

1. **Microservices**: Split into crawler, scorer, API services
2. **Event-driven**: Use message queues for async processing
3. **Distributed**: Add Kubernetes for scale
4. **ML pipeline**: Train custom models on labeled data
5. **Real-time**: WebSocket-based live scoring

---

For implementation details, see the source code and inline documentation.
