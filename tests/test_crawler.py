"""Tests for crawler module."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from geo_auditor.crawler import crawl_url, crawl_sitemap


def test_crawl_url_success():
    """Test successful URL crawling."""
    result = crawl_url('https://example.com')
    
    assert result['url'] == 'https://example.com'
    assert result['status_code'] == 200
    assert result['html'] is not None
    assert result['error'] is None
    assert 'Example Domain' in result['html']


def test_crawl_url_invalid():
    """Test crawling invalid URL."""
    result = crawl_url('https://this-domain-does-not-exist-12345.com')
    
    assert result['error'] is not None
    assert result['html'] is None


def test_crawl_url_timeout():
    """Test timeout handling."""
    # Use a very short timeout to force timeout
    result = crawl_url('https://example.com', timeout=0.001)
    
    assert result['error'] is not None


def test_crawl_sitemap():
    """Test sitemap crawling."""
    # This is a mock test - in real scenario, you'd use a test sitemap
    urls = crawl_sitemap('https://example.com/sitemap.xml', max_urls=10)
    
    # Should return a list (empty or with URLs)
    assert isinstance(urls, list)
