# Backend (FastAPI) - Work in Progress

⚠️ **This backend API is not currently active in the GEO Auditor project.**

The main application currently uses the **core library** (`geo_auditor/`) directly through the CLI and Streamlit dashboard, without requiring a separate API server.

## About This Backend

This is a FastAPI-based REST API server with MongoDB integration, intended for future development of a web service architecture for GEO Auditor.

**Current Status**: Placeholder/boilerplate code  
**Active Implementation**: Direct library usage via CLI and Streamlit dashboard

## Current Implementation

The `server.py` file contains a basic FastAPI setup with:
- CORS middleware configuration
- MongoDB connection using Motor (async driver)
- Example routes for status checks
- Environment variable configuration via `.env`

## Future Development Ideas

This FastAPI backend could be developed to provide:

- **RESTful API**: Endpoints for GEO analysis requests
  - `POST /api/analyze` - Analyze a single URL
  - `POST /api/batch` - Batch analysis of multiple URLs
  - `GET /api/results/{id}` - Retrieve analysis results
  - `GET /api/history` - Historical tracking
  
- **Asynchronous Processing**: 
  - Background task queue for crawling
  - WebSocket support for real-time progress updates
  - Celery integration for distributed processing

- **Data Persistence**:
  - Store analysis results in MongoDB
  - Historical tracking and trend analysis
  - User accounts and saved projects

- **Advanced Features**:
  - Scheduled monitoring (cron-like jobs)
  - Webhook notifications for score changes
  - API authentication and rate limiting
  - Multi-tenant support

- **Integration with Frontend**:
  - Serve the React frontend (see `frontend/` folder)
  - WebSocket connections for live updates
  - JWT authentication

## Tech Stack

- **FastAPI**: Modern Python web framework
- **Motor**: Async MongoDB driver
- **Pydantic**: Data validation and settings
- **python-dotenv**: Environment configuration

## Setup (if developing)

### Prerequisites
- MongoDB instance (local or cloud)
- Python 3.8+

### Installation

```bash
cd backend
pip install fastapi uvicorn motor python-dotenv
```

### Configuration

Create a `.env` file:
```env
MONGO_URL=mongodb://localhost:27017
DB_NAME=geo_auditor
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
```

### Run

```bash
uvicorn server:app --reload
```

API runs on [http://localhost:8000](http://localhost:8000)  
API docs: [http://localhost:8000/docs](http://localhost:8000/docs)

## Integration with GEO Auditor

To integrate the core library into this API:

```python
from geo_auditor import crawl_url, extract_content, compute_features, score_page

@api_router.post("/api/analyze")
async def analyze_url(url: str):
    # Crawl
    result = crawl_url(url)
    
    # Extract
    content = extract_content(result['html'])
    
    # Compute features
    features = compute_features(content, content['text_content'])
    
    # Score
    score = score_page(url, content, features)
    
    # Store in MongoDB
    await db.analyses.insert_one({
        'url': url,
        'timestamp': datetime.now(timezone.utc),
        'score': score
    })
    
    return score
```

## Contributing

If you'd like to develop this backend:

1. See the main project's `CONTRIBUTING.md`
2. Coordinate with the frontend development
3. Import and use the `geo_auditor` core library
4. Add comprehensive error handling and validation
5. Implement proper async patterns for I/O operations

---

**For active development, use the Streamlit dashboard or CLI:**
```bash
# Streamlit dashboard
streamlit run dashboard/app.py

# CLI
python cli/geo.py scan https://example.com
```
