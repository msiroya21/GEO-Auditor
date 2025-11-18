"""Scoring module for computing GEO readiness score."""

from typing import Dict, List
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
import numpy as np


# Default query list for out-of-the-box functionality
DEFAULT_QUERIES = [
    "what is this page about",
    "main topics",
    "key information"
]

# Lazy load the embedding model
_embedding_model = None


def get_embedding_model():
    """Get or initialize the embedding model."""
    global _embedding_model
    if _embedding_model is None:
        _embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
    return _embedding_model


def compute_geo_score(sub_scores: Dict[str, float]) -> float:
    """Compute overall GEO score from sub-scores.
    
    Formula:
    GEO = 0.35*Retrievability + 0.25*ContentStructure + 0.20*Citeability
          + 0.10*Readability + 0.10*MetadataQuality
    
    Args:
        sub_scores: Dictionary of sub-scores (0-100)
        
    Returns:
        Overall GEO score (0-100)
    """
    weights = {
        'retrievability': 0.35,
        'content_structure': 0.25,
        'citeability': 0.20,
        'readability': 0.10,
        'metadata_quality': 0.10,
    }
    
    geo_score = sum(
        sub_scores.get(key, 0) * weight
        for key, weight in weights.items()
    )
    
    return round(geo_score, 2)


def score_page(url: str, content: Dict, features: Dict, 
               queries: List[str] = None) -> Dict[str, any]:
    """Compute comprehensive GEO score for a page.
    
    Args:
        url: Page URL
        content: Extracted content dictionary
        features: Computed features dictionary
        queries: List of queries to test retrieval (uses DEFAULT_QUERIES if None)
        
    Returns:
        Dictionary containing:
            - geo_score: Overall GEO score (0-100)
            - sub_scores: Dictionary of sub-scores
            - retrievability_details: Details on retrieval performance
            - url: The scored URL
    """
    if queries is None:
        queries = DEFAULT_QUERIES
    
    # Compute sub-scores
    retrievability = _score_retrievability(content, features, queries)
    content_structure = _score_content_structure(features)
    citeability = _score_citeability(features)
    readability = _score_readability(features)
    metadata_quality = _score_metadata_quality(features)
    
    sub_scores = {
        'retrievability': retrievability['score'],
        'content_structure': content_structure,
        'citeability': citeability,
        'readability': readability,
        'metadata_quality': metadata_quality,
    }
    
    geo_score = compute_geo_score(sub_scores)
    
    return {
        'url': url,
        'geo_score': geo_score,
        'sub_scores': sub_scores,
        'retrievability_details': retrievability,
    }


def _score_retrievability(content: Dict, features: Dict, 
                         queries: List[str]) -> Dict[str, any]:
    """Score retrievability using BM25 and semantic similarity."""
    text = content['text_content']
    
    if not text or len(text.split()) < 10:
        return {'score': 0, 'bm25_scores': [], 'semantic_scores': []}
    
    # Tokenize text into sentences for retrieval
    sentences = text.split('. ')
    tokenized_sentences = [s.lower().split() for s in sentences if s]
    
    if not tokenized_sentences:
        return {'score': 0, 'bm25_scores': [], 'semantic_scores': []}
    
    # BM25 retrieval
    bm25 = BM25Okapi(tokenized_sentences)
    bm25_scores = []
    
    for query in queries:
        tokenized_query = query.lower().split()
        scores = bm25.get_scores(tokenized_query)
        max_score = max(scores) if len(scores) > 0 else 0
        bm25_scores.append(max_score)
    
    avg_bm25 = np.mean(bm25_scores) if bm25_scores else 0
    
    # Semantic similarity using MiniLM
    try:
        model = get_embedding_model()
        query_embeddings = model.encode(queries)
        # Use first 1000 chars to avoid memory issues
        text_snippet = text[:1000]
        text_embedding = model.encode([text_snippet])[0]
        
        semantic_scores = []
        for q_emb in query_embeddings:
            similarity = np.dot(q_emb, text_embedding) / (
                np.linalg.norm(q_emb) * np.linalg.norm(text_embedding)
            )
            semantic_scores.append(similarity)
        
        avg_semantic = np.mean(semantic_scores) if semantic_scores else 0
    except Exception as e:
        print(f"Semantic scoring error: {e}")
        semantic_scores = []
        avg_semantic = 0
    
    # Combine BM25 and semantic scores
    # Normalize BM25 score (typical range 0-10) to 0-1
    norm_bm25 = min(avg_bm25 / 10, 1.0)
    # Semantic scores are already -1 to 1, normalize to 0-1
    norm_semantic = (avg_semantic + 1) / 2
    
    # Weighted combination (60% BM25, 40% semantic)
    combined_score = (0.6 * norm_bm25 + 0.4 * norm_semantic) * 100
    
    return {
        'score': round(combined_score, 2),
        'bm25_scores': [round(s, 3) for s in bm25_scores],
        'semantic_scores': [round(s, 3) for s in semantic_scores],
        'avg_bm25': round(avg_bm25, 3),
        'avg_semantic': round(avg_semantic, 3),
    }


def _score_content_structure(features: Dict) -> float:
    """Score content structure quality."""
    score = 0
    
    # Heading structure (40 points)
    if features['h1_count'] == 1:
        score += 15
    elif features['h1_count'] > 1:
        score += 5
    
    if features['h2_count'] >= 2:
        score += 15
    elif features['h2_count'] == 1:
        score += 8
    
    if features['total_headings'] >= 5:
        score += 10
    elif features['total_headings'] >= 3:
        score += 5
    
    # Q&A pattern (20 points)
    if features['has_qa_pattern']:
        score += 20
    
    # Lists and steps (20 points)
    if features['has_lists']:
        score += 10
    if features['has_steps']:
        score += 10
    
    # Structured data (20 points)
    if features['has_json_ld']:
        score += 20
    
    return min(score, 100)


def _score_citeability(features: Dict) -> float:
    """Score citeability (how citation-worthy the content is)."""
    score = 0
    
    # Outbound references (40 points)
    if features['outbound_link_count'] >= 10:
        score += 40
    elif features['outbound_link_count'] >= 5:
        score += 30
    elif features['outbound_link_count'] >= 2:
        score += 20
    elif features['outbound_link_count'] >= 1:
        score += 10
    
    # Citation density (30 points)
    if features['citation_density'] >= 5:
        score += 30
    elif features['citation_density'] >= 2:
        score += 20
    elif features['citation_density'] >= 1:
        score += 10
    
    # Answerable spans (30 points)
    if features['answerable_span_count'] >= 5:
        score += 30
    elif features['answerable_span_count'] >= 3:
        score += 20
    elif features['answerable_span_count'] >= 1:
        score += 10
    
    return min(score, 100)


def _score_readability(features: Dict) -> float:
    """Score readability and clarity."""
    score = 0
    
    # Average sentence length (50 points)
    # Ideal: 15-20 words per sentence
    avg_len = features['avg_sentence_length']
    if 15 <= avg_len <= 20:
        score += 50
    elif 10 <= avg_len <= 25:
        score += 35
    elif avg_len > 0:
        score += 20
    
    # Short sentences ratio (50 points)
    # Good readability has ~40-60% short sentences
    ratio = features['short_sentences_ratio']
    if 0.4 <= ratio <= 0.6:
        score += 50
    elif 0.3 <= ratio <= 0.7:
        score += 35
    elif ratio > 0:
        score += 20
    
    return min(score, 100)


def _score_metadata_quality(features: Dict) -> float:
    """Score metadata quality."""
    score = 0
    
    # Title presence and quality (50 points)
    if features['has_title']:
        score += 20
        title_len = features['title_length']
        if 30 <= title_len <= 60:
            score += 30
        elif 20 <= title_len <= 70:
            score += 20
        elif title_len > 0:
            score += 10
    
    # Meta description presence and quality (50 points)
    if features['has_meta_description']:
        score += 20
        desc_len = features['meta_description_length']
        if 120 <= desc_len <= 160:
            score += 30
        elif 100 <= desc_len <= 180:
            score += 20
        elif desc_len > 0:
            score += 10
    
    return min(score, 100)
