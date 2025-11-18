"""Content extraction module for parsing HTML."""

from bs4 import BeautifulSoup
from typing import Dict, List, Optional
import json
import re


def extract_content(html: str) -> Dict[str, any]:
    """Extract structured content from HTML.
    
    Args:
        html: Raw HTML string
        
    Returns:
        Dictionary containing extracted content:
            - title: Page title
            - meta_description: Meta description
            - headings: Dictionary of H1-H6 headings
            - text_content: Main text content
            - links: List of outbound links
            - has_json_ld: Boolean indicating JSON-LD presence
            - json_ld_data: Parsed JSON-LD data if present
            - has_qa_pattern: Boolean indicating Q&A pattern
            - has_lists: Boolean indicating presence of lists
            - has_steps: Boolean indicating step-by-step content
    """
    soup = BeautifulSoup(html, 'html.parser')
    
    content = {
        'title': _extract_title(soup),
        'meta_description': _extract_meta_description(soup),
        'headings': _extract_headings(soup),
        'text_content': '',
        'links': _extract_links(soup),
        'has_json_ld': False,
        'json_ld_data': None,
        'has_qa_pattern': False,
        'has_lists': False,
        'has_steps': False,
    }
    
    # Check for JSON-LD structured data BEFORE removing scripts
    json_ld = soup.find('script', type='application/ld+json')
    if json_ld:
        content['has_json_ld'] = True
        try:
            content['json_ld_data'] = json.loads(json_ld.string)
        except:
            pass
    
    # Remove script and style elements AFTER checking JSON-LD
    for script in soup(["script", "style", "nav", "footer", "header"]):
        script.decompose()
    
    # Extract text content after cleanup
    content['text_content'] = _extract_text(soup)
    
    # Detect Q&A patterns
    content['has_qa_pattern'] = _detect_qa_pattern(soup, content['text_content'])
    
    # Detect lists and steps
    content['has_lists'] = len(soup.find_all(['ul', 'ol'])) > 0
    content['has_steps'] = _detect_steps(soup, content['text_content'])
    
    return content


def _extract_title(soup: BeautifulSoup) -> Optional[str]:
    """Extract page title."""
    title_tag = soup.find('title')
    if title_tag:
        return title_tag.get_text().strip()
    
    # Fallback to first H1
    h1 = soup.find('h1')
    if h1:
        return h1.get_text().strip()
    
    return None


def _extract_meta_description(soup: BeautifulSoup) -> Optional[str]:
    """Extract meta description."""
    meta = soup.find('meta', attrs={'name': 'description'})
    if meta and meta.get('content'):
        return meta['content'].strip()
    return None


def _extract_headings(soup: BeautifulSoup) -> Dict[str, List[str]]:
    """Extract all headings organized by level."""
    headings = {'h1': [], 'h2': [], 'h3': [], 'h4': [], 'h5': [], 'h6': []}
    
    for level in range(1, 7):
        tag = f'h{level}'
        for heading in soup.find_all(tag):
            text = heading.get_text().strip()
            if text:
                headings[tag].append(text)
    
    return headings


def _extract_text(soup: BeautifulSoup) -> str:
    """Extract main text content."""
    # Get text from main content area if exists
    main = soup.find('main') or soup.find('article') or soup.find('body')
    if main:
        text = main.get_text(separator=' ', strip=True)
        # Clean up extra whitespace
        text = re.sub(r'\s+', ' ', text)
        return text
    return ""


def _extract_links(soup: BeautifulSoup) -> List[str]:
    """Extract outbound links."""
    links = []
    for a_tag in soup.find_all('a', href=True):
        href = a_tag['href']
        if href.startswith('http'):
            links.append(href)
    return links


def _detect_qa_pattern(soup: BeautifulSoup, text: str) -> bool:
    """Detect Q&A patterns in content."""
    # Check for FAQ schema
    if soup.find('div', class_=re.compile(r'faq', re.I)):
        return True
    
    # Check for question patterns in text
    question_patterns = [
        r'\b(what|how|why|when|where|who)\b.*\?',
        r'\bQ:\s*',
        r'\bQuestion:\s*',
    ]
    
    for pattern in question_patterns:
        if re.search(pattern, text, re.I):
            return True
    
    return False


def _detect_steps(soup: BeautifulSoup, text: str) -> bool:
    """Detect step-by-step content."""
    # Check for ordered lists
    if soup.find('ol'):
        return True
    
    # Check for step patterns in text
    step_patterns = [
        r'step\s+\d+',
        r'\d+\.\s+[A-Z]',
        r'first.*second.*third',
    ]
    
    for pattern in step_patterns:
        if re.search(pattern, text, re.I):
            return True
    
    return False
