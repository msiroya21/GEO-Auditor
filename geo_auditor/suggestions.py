"""Suggestions module for generating improvement recommendations."""

from typing import Dict, List


def generate_suggestions(features: Dict, sub_scores: Dict) -> List[Dict[str, str]]:
    """Generate actionable suggestions to improve GEO score.
    
    Args:
        features: Computed features dictionary
        sub_scores: Sub-scores dictionary
        
    Returns:
        List of suggestion dictionaries with 'category' and 'suggestion' keys
    """
    suggestions = []
    
    # Retrievability suggestions
    if sub_scores['retrievability'] < 50:
        suggestions.append({
            'category': 'Retrievability',
            'priority': 'HIGH',
            'suggestion': 'Improve keyword relevance by adding clear topic-focused content that matches common search queries.'
        })
    
    # Content Structure suggestions
    if sub_scores['content_structure'] < 70:
        if features['h1_count'] == 0:
            suggestions.append({
                'category': 'Content Structure',
                'priority': 'HIGH',
                'suggestion': 'Add a clear H1 heading that describes the main topic.'
            })
        elif features['h1_count'] > 1:
            suggestions.append({
                'category': 'Content Structure',
                'priority': 'MEDIUM',
                'suggestion': 'Use only one H1 heading per page for better structure.'
            })
        
        if features['h2_count'] < 2:
            suggestions.append({
                'category': 'Content Structure',
                'priority': 'MEDIUM',
                'suggestion': 'Add more H2 subheadings to organize content into clear sections.'
            })
        
        if not features['has_json_ld']:
            suggestions.append({
                'category': 'Content Structure',
                'priority': 'HIGH',
                'suggestion': 'Add JSON-LD structured data (Schema.org) to help engines understand your content.'
            })
        
        if not features['has_lists']:
            suggestions.append({
                'category': 'Content Structure',
                'priority': 'MEDIUM',
                'suggestion': 'Use bullet points or numbered lists to make information easier to scan and extract.'
            })
    
    # Citeability suggestions
    if sub_scores['citeability'] < 60:
        if features['outbound_link_count'] < 3:
            suggestions.append({
                'category': 'Citeability',
                'priority': 'MEDIUM',
                'suggestion': 'Add references to authoritative sources to increase credibility and citeability.'
            })
        
        if features['answerable_span_count'] < 3:
            suggestions.append({
                'category': 'Citeability',
                'priority': 'HIGH',
                'suggestion': 'Include more short, direct statements that can be easily quoted or cited (5-20 word sentences).'
            })
    
    # Readability suggestions
    if sub_scores['readability'] < 60:
        if features['avg_sentence_length'] > 25:
            suggestions.append({
                'category': 'Readability',
                'priority': 'MEDIUM',
                'suggestion': 'Break down long sentences into shorter ones (aim for 15-20 words per sentence).'
            })
        elif features['avg_sentence_length'] < 10:
            suggestions.append({
                'category': 'Readability',
                'priority': 'LOW',
                'suggestion': 'Consider combining very short sentences for better flow.'
            })
    
    # Metadata suggestions
    if sub_scores['metadata_quality'] < 70:
        if not features['has_title']:
            suggestions.append({
                'category': 'Metadata',
                'priority': 'HIGH',
                'suggestion': 'Add a descriptive page title (30-60 characters).'
            })
        elif features['title_length'] < 30 or features['title_length'] > 70:
            suggestions.append({
                'category': 'Metadata',
                'priority': 'MEDIUM',
                'suggestion': f'Optimize title length (currently {features["title_length"]} chars, aim for 30-60).'
            })
        
        if not features['has_meta_description']:
            suggestions.append({
                'category': 'Metadata',
                'priority': 'HIGH',
                'suggestion': 'Add a meta description (120-160 characters) summarizing the page content.'
            })
        elif features['meta_description_length'] < 100 or features['meta_description_length'] > 180:
            suggestions.append({
                'category': 'Metadata',
                'priority': 'MEDIUM',
                'suggestion': f'Optimize meta description length (currently {features["meta_description_length"]} chars, aim for 120-160).'
            })
    
    # Q&A pattern suggestion
    if not features['has_qa_pattern'] and sub_scores['content_structure'] < 80:
        suggestions.append({
            'category': 'Content Structure',
            'priority': 'LOW',
            'suggestion': 'Consider adding FAQ sections or Q&A format content to improve discoverability.'
        })
    
    # Sort by priority
    priority_order = {'HIGH': 0, 'MEDIUM': 1, 'LOW': 2}
    suggestions.sort(key=lambda x: priority_order[x['priority']])
    
    return suggestions
