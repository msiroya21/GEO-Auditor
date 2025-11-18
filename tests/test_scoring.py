"""Tests for scoring module."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from geo_auditor.scoring import compute_geo_score, DEFAULT_QUERIES
from geo_auditor.features import compute_features
from geo_auditor.extractor import extract_content


def test_compute_geo_score():
    """Test GEO score computation."""
    sub_scores = {
        'retrievability': 80,
        'content_structure': 70,
        'citeability': 60,
        'readability': 75,
        'metadata_quality': 85,
    }
    
    geo_score = compute_geo_score(sub_scores)
    
    # Expected: 0.35*80 + 0.25*70 + 0.20*60 + 0.10*75 + 0.10*85 = 73.5
    assert 73 <= geo_score <= 74


def test_score_ranges():
    """Test that all scores are in valid range."""
    sub_scores = {
        'retrievability': 100,
        'content_structure': 100,
        'citeability': 100,
        'readability': 100,
        'metadata_quality': 100,
    }
    
    geo_score = compute_geo_score(sub_scores)
    assert 0 <= geo_score <= 100


def test_default_queries():
    """Test that default queries are defined."""
    assert len(DEFAULT_QUERIES) > 0
    assert isinstance(DEFAULT_QUERIES, list)
    assert all(isinstance(q, str) for q in DEFAULT_QUERIES)
