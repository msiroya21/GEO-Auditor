"""Utility functions for GEO Auditor."""

import json
import csv
from typing import Dict, List
from pathlib import Path
import numpy as np


class NumpyEncoder(json.JSONEncoder):
    """Custom JSON encoder for numpy types."""
    def default(self, obj):
        if isinstance(obj, (np.integer, np.floating)):
            return float(obj)
        elif isinstance(obj, np.ndarray):
            return obj.tolist()
        return super().default(obj)


def save_results_json(results: Dict or List[Dict], filepath: str):
    """Save results to JSON file.
    
    Args:
        results: Dictionary or list of dictionaries to save
        filepath: Output file path
    """
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False, cls=NumpyEncoder)
    print(f"Results saved to {filepath}")


def save_results_csv(results: List[Dict], filepath: str):
    """Save results to CSV file.
    
    Args:
        results: List of result dictionaries
        filepath: Output file path
    """
    if not results:
        print("No results to save")
        return
    
    # Flatten nested dictionaries for CSV
    flattened = []
    for result in results:
        flat = {
            'url': result.get('url', ''),
            'geo_score': result.get('geo_score', 0),
            'retrievability': result.get('sub_scores', {}).get('retrievability', 0),
            'content_structure': result.get('sub_scores', {}).get('content_structure', 0),
            'citeability': result.get('sub_scores', {}).get('citeability', 0),
            'readability': result.get('sub_scores', {}).get('readability', 0),
            'metadata_quality': result.get('sub_scores', {}).get('metadata_quality', 0),
        }
        flattened.append(flat)
    
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=flattened[0].keys())
        writer.writeheader()
        writer.writerows(flattened)
    
    print(f"Results saved to {filepath}")


def format_score_display(score: float) -> str:
    """Format score with color coding for terminal display.
    
    Args:
        score: Score value (0-100)
        
    Returns:
        Formatted string with score
    """
    if score >= 80:
        return f"🟢 {score:.1f}"
    elif score >= 60:
        return f"🟡 {score:.1f}"
    elif score >= 40:
        return f"🟠 {score:.1f}"
    else:
        return f"🔴 {score:.1f}"
