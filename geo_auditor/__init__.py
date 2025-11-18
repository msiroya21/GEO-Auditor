"""GEO Auditor - A tool to assess Generative Engine Optimization readiness."""

__version__ = "0.1.0"
__author__ = "GEO Auditor Contributors"

from .crawler import crawl_url, crawl_sitemap, discover_sitemap
from .extractor import extract_content
from .features import compute_features
from .scoring import score_page, compute_geo_score
from .suggestions import generate_suggestions

__all__ = [
    "crawl_url",
    "crawl_sitemap",
    "discover_sitemap",
    "extract_content",
    "compute_features",
    "score_page",
    "compute_geo_score",
    "generate_suggestions",
]
