"""Feature computation module for GEO scoring."""

from typing import Dict, List
import re
from statistics import mean


def compute_features(content: Dict, text: str) -> Dict[str, any]:
    """Compute features from extracted content.
    
    Args:
        content: Extracted content dictionary from extractor
        text: Main text content
        
    Returns:
        Dictionary of computed features
    """
    features = {
        # Content structure
        'has_title': content['title'] is not None,
        'has_meta_description': content['meta_description'] is not None,
        'title_length': len(content['title']) if content['title'] else 0,
        'meta_description_length': len(content['meta_description']) if content['meta_description'] else 0,
        
        # Heading structure
        'h1_count': len(content['headings']['h1']),
        'h2_count': len(content['headings']['h2']),
        'h3_count': len(content['headings']['h3']),
        'total_headings': sum(len(h) for h in content['headings'].values()),
        
        # Content quality
        'word_count': len(text.split()),
        'avg_sentence_length': _compute_avg_sentence_length(text),
        'short_sentences_ratio': _compute_short_sentences_ratio(text),
        
        # Structure patterns
        'has_qa_pattern': content['has_qa_pattern'],
        'has_lists': content['has_lists'],
        'has_steps': content['has_steps'],
        
        # Structured data
        'has_json_ld': content['has_json_ld'],
        
        # Citations and references
        'outbound_link_count': len(content['links']),
        'citation_density': _compute_citation_density(text, content['links']),
        
        # Answerable content
        'answerable_spans': _extract_answerable_spans(text),
        'answerable_span_count': 0,  # Will be set below
    }
    
    features['answerable_span_count'] = len(features['answerable_spans'])
    
    return features


def _compute_avg_sentence_length(text: str) -> float:
    """Compute average sentence length in words."""
    if not text:
        return 0.0
    
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if not sentences:
        return 0.0
    
    word_counts = [len(s.split()) for s in sentences]
    return mean(word_counts) if word_counts else 0.0


def _compute_short_sentences_ratio(text: str) -> float:
    """Compute ratio of short sentences (<=15 words)."""
    if not text:
        return 0.0
    
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if not sentences:
        return 0.0
    
    short_count = sum(1 for s in sentences if len(s.split()) <= 15)
    return short_count / len(sentences)


def _compute_citation_density(text: str, links: List[str]) -> float:
    """Compute citation density (links per 1000 words)."""
    word_count = len(text.split())
    if word_count == 0:
        return 0.0
    
    return (len(links) / word_count) * 1000


def _extract_answerable_spans(text: str) -> List[str]:
    """Extract short, direct answerable spans from text.
    
    These are sentences that could directly answer questions,
    typically 5-20 words long and contain key information.
    """
    if not text:
        return []
    
    sentences = re.split(r'[.!?]+', text)
    answerable = []
    
    for sentence in sentences:
        sentence = sentence.strip()
        word_count = len(sentence.split())
        
        # Target short, informative sentences
        if 5 <= word_count <= 20:
            # Check if sentence contains key patterns
            if any([
                re.search(r'\bis\b', sentence, re.I),
                re.search(r'\bare\b', sentence, re.I),
                re.search(r'\bcan\b', sentence, re.I),
                re.search(r'\bmeans\b', sentence, re.I),
                re.search(r'\brefers to\b', sentence, re.I),
            ]):
                answerable.append(sentence)
    
    return answerable[:10]  # Return top 10
