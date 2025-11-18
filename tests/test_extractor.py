"""Tests for extractor module."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from geo_auditor.extractor import extract_content


SAMPLE_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Test Page Title</title>
    <meta name="description" content="This is a test page description">
    <script type="application/ld+json">
    {"@context": "https://schema.org", "@type": "Article"}
    </script>
</head>
<body>
    <h1>Main Heading</h1>
    <h2>Subheading One</h2>
    <p>This is a paragraph with some content.</p>
    <h2>Subheading Two</h2>
    <ul>
        <li>Item 1</li>
        <li>Item 2</li>
    </ul>
    <p>What is this about? It's about testing.</p>
    <ol>
        <li>Step 1: Do this</li>
        <li>Step 2: Do that</li>
    </ol>
    <a href="https://example.com">External Link</a>
</body>
</html>
"""


def test_extract_title():
    """Test title extraction."""
    content = extract_content(SAMPLE_HTML)
    assert content['title'] == 'Test Page Title'


def test_extract_meta_description():
    """Test meta description extraction."""
    content = extract_content(SAMPLE_HTML)
    assert content['meta_description'] == 'This is a test page description'


def test_extract_headings():
    """Test heading extraction."""
    content = extract_content(SAMPLE_HTML)
    
    assert len(content['headings']['h1']) == 1
    assert 'Main Heading' in content['headings']['h1']
    
    assert len(content['headings']['h2']) == 2
    assert 'Subheading One' in content['headings']['h2']


def test_detect_json_ld():
    """Test JSON-LD detection."""
    content = extract_content(SAMPLE_HTML)
    assert content['has_json_ld'] is True
    assert content['json_ld_data'] is not None


def test_detect_lists():
    """Test list detection."""
    content = extract_content(SAMPLE_HTML)
    assert content['has_lists'] is True


def test_detect_steps():
    """Test step detection."""
    content = extract_content(SAMPLE_HTML)
    assert content['has_steps'] is True


def test_detect_qa_pattern():
    """Test Q&A pattern detection."""
    content = extract_content(SAMPLE_HTML)
    # The sample has "What is this about?"
    assert content['has_qa_pattern'] is True


def test_extract_links():
    """Test link extraction."""
    content = extract_content(SAMPLE_HTML)
    assert len(content['links']) > 0
    assert 'https://example.com' in content['links']
