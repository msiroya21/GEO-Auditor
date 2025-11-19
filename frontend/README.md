# Frontend (React) - Work in Progress

⚠️ **This frontend is not currently active in the GEO Auditor project.**

The main user interface is currently the **Streamlit dashboard** (`dashboard/app.py`), which provides all the interactive analysis and visualization features.

## About This Frontend

This is a React-based frontend scaffolded with Create React App, intended for future development of a more advanced web interface for GEO Auditor.

**Current Status**: Placeholder/boilerplate code
**Active UI**: Streamlit dashboard (see root README.md)

## Future Development Ideas

This React frontend could be developed to provide:

- **Modern Web Interface**: Professional web app UI with shadcn/ui components
- **Real-time Analysis**: WebSocket connections for live crawling progress
- **Advanced Visualizations**: Interactive charts using Plotly.js or D3.js
- **Historical Tracking**: View score changes over time
- **Competitive Analysis**: Compare multiple domains side-by-side
- **Team Collaboration**: Multi-user access with authentication
- **API Integration**: Connect to the FastAPI backend (see `backend/` folder)
- **Chrome Extension**: Browser extension for on-page GEO analysis

## Tech Stack

- **React** 18+ with functional components and hooks
- **Tailwind CSS** for styling
- **shadcn/ui** component library
- **CRACO** for custom Create React App configuration

## Setup (if developing)

```bash
cd frontend
npm install
npm start
```

Runs on [http://localhost:3000](http://localhost:3000)

## Contributing

If you'd like to develop this frontend:

1. See the main project's `CONTRIBUTING.md`
2. Coordinate with the backend API development
3. Ensure feature parity with the Streamlit dashboard
4. Follow the existing shadcn/ui component patterns

---

**For active development, use the Streamlit dashboard:**
```bash
streamlit run dashboard/app.py
```
