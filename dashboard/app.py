"""Streamlit dashboard for GEO Auditor."""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

import streamlit as st
from geo_auditor import (
    crawl_url, extract_content, compute_features, 
    score_page, generate_suggestions
)
from geo_auditor.scoring import DEFAULT_QUERIES
import pandas as pd
import time


# Page config
st.set_page_config(
    page_title="GEO Auditor",
    page_icon="🔍",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        margin-bottom: 1rem;
    }
    .score-card {
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
        font-size: 1.2rem;
    }
    .score-excellent {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    .score-good {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        color: white;
    }
    .score-fair {
        background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
        color: #333;
    }
    .score-poor {
        background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
        color: #333;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🔍 GEO Auditor</div>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.2rem; color: #666;">'
            'Assess your content\'s Generative Engine Optimization readiness'
            '</p>', unsafe_allow_html=True)

st.markdown("---")

# Sidebar
with st.sidebar:
    st.header("About GEO Auditor")
    st.markdown("""
    **GEO (Generative Engine Optimization)** measures how well your content 
    performs in LLM-powered search and generative engines.
    
    This tool analyzes:
    - 📊 Retrievability
    - 🏗️ Content Structure  
    - 📝 Citeability
    - 📖 Readability
    - 🏷️ Metadata Quality
    """)
    
    st.markdown("---")
    st.markdown("**Scoring Guide:**")
    st.markdown("🟢 80-100: Excellent")
    st.markdown("🟡 60-79: Good")
    st.markdown("🟠 40-59: Fair")
    st.markdown("🔴 0-39: Needs Work")

# Main content
tab1, tab2 = st.tabs(["Single URL Scan", "Batch Analysis"])

with tab1:
    st.header("Scan a URL")
    
    col1, col2 = st.columns([3, 1])
    
    with col1:
        url = st.text_input("Enter URL to analyze:", placeholder="https://example.com")
    
    with col2:
        use_custom_queries = st.checkbox("Custom queries", value=False)
    
    if use_custom_queries:
        custom_queries = st.text_area(
            "Enter queries (one per line):",
            value="\n".join(DEFAULT_QUERIES),
            height=100
        )
        queries = [q.strip() for q in custom_queries.split('\n') if q.strip()]
    else:
        queries = DEFAULT_QUERIES
    
    if st.button("🔍 Analyze", type="primary", use_container_width=True):
        if not url:
            st.error("Please enter a URL")
        else:
            with st.spinner("Analyzing page..."):
                try:
                    # Progress
                    progress_bar = st.progress(0)
                    status_text = st.empty()
                    
                    # Crawl
                    status_text.text("Fetching page...")
                    progress_bar.progress(20)
                    crawl_result = crawl_url(url)
                    
                    if crawl_result['error']:
                        st.error(f"Error: {crawl_result['error']}")
                    else:
                        # Extract
                        status_text.text("Extracting content...")
                        progress_bar.progress(40)
                        content = extract_content(crawl_result['html'])
                        
                        # Compute features
                        status_text.text("Computing features...")
                        progress_bar.progress(60)
                        features = compute_features(content, content['text_content'])
                        
                        # Score
                        status_text.text("Calculating GEO score...")
                        progress_bar.progress(80)
                        result = score_page(url, content, features, queries)
                        
                        # Generate suggestions
                        suggestions = generate_suggestions(features, result['sub_scores'])
                        
                        progress_bar.progress(100)
                        status_text.text("Analysis complete!")
                        time.sleep(0.5)
                        progress_bar.empty()
                        status_text.empty()
                        
                        # Display results
                        st.markdown("---")
                        st.subheader("📊 Results")
                        
                        # Overall score
                        geo_score = result['geo_score']
                        if geo_score >= 80:
                            score_class = "score-excellent"
                            emoji = "🟢"
                        elif geo_score >= 60:
                            score_class = "score-good"
                            emoji = "🟡"
                        elif geo_score >= 40:
                            score_class = "score-fair"
                            emoji = "🟠"
                        else:
                            score_class = "score-poor"
                            emoji = "🔴"
                        
                        st.markdown(
                            f'<div class="score-card {score_class}">'
                            f'<div style="font-size: 3rem;">{emoji}</div>'
                            f'<div style="font-size: 2.5rem; font-weight: bold;">{geo_score:.1f}/100</div>'
                            f'<div>Overall GEO Score</div>'
                            f'</div>',
                            unsafe_allow_html=True
                        )
                        
                        st.markdown("")
                        
                        # Sub-scores
                        st.subheader("Detailed Scores")
                        
                        cols = st.columns(5)
                        sub_scores = result['sub_scores']
                        score_items = [
                            ("Retrievability", sub_scores['retrievability'], "📊"),
                            ("Structure", sub_scores['content_structure'], "🏗️"),
                            ("Citeability", sub_scores['citeability'], "📝"),
                            ("Readability", sub_scores['readability'], "📖"),
                            ("Metadata", sub_scores['metadata_quality'], "🏷️"),
                        ]
                        
                        for col, (name, score, icon) in zip(cols, score_items):
                            with col:
                                st.metric(label=f"{icon} {name}", value=f"{score:.0f}/100")
                        
                        # Retrievability details
                        with st.expander("🔍 Retrievability Details", expanded=False):
                            ret_details = result['retrievability_details']
                            st.write(f"**Average BM25 Score:** {ret_details.get('avg_bm25', 0):.3f}")
                            st.write(f"**Average Semantic Score:** {ret_details.get('avg_semantic', 0):.3f}")
                        
                        # Content structure
                        with st.expander("📄 Content Structure", expanded=False):
                            col1, col2 = st.columns(2)
                            with col1:
                                st.write("**Headings:**")
                                st.write(f"- H1: {features['h1_count']}")
                                st.write(f"- H2: {features['h2_count']}")
                                st.write(f"- H3: {features['h3_count']}")
                                st.write(f"- Total: {features['total_headings']}")
                            with col2:
                                st.write("**Features:**")
                                st.write(f"- Word Count: {features['word_count']}")
                                st.write(f"- Has Lists: {'✓' if features['has_lists'] else '✗'}")
                                st.write(f"- Has Q&A: {'✓' if features['has_qa_pattern'] else '✗'}")
                                st.write(f"- JSON-LD: {'✓' if features['has_json_ld'] else '✗'}")
                        
                        # Suggestions
                        st.markdown("---")
                        st.subheader("💡 Suggestions for Improvement")
                        
                        if suggestions:
                            for i, sugg in enumerate(suggestions, 1):
                                priority_color = {
                                    'HIGH': '🔴',
                                    'MEDIUM': '🟡',
                                    'LOW': '🟢'
                                }
                                icon = priority_color.get(sugg['priority'], '🔵')
                                
                                st.markdown(
                                    f"**{i}. {icon} [{sugg['category']}] - {sugg['priority']} Priority**"
                                )
                                st.write(sugg['suggestion'])
                                st.markdown("")
                        else:
                            st.success("Great job! No major improvements needed.")
                        
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
                    st.exception(e)

with tab2:
    st.header("Batch URL Analysis")
    st.info("Upload a list of URLs to analyze multiple pages at once.")
    
    urls_input = st.text_area(
        "Enter URLs (one per line):",
        placeholder="https://example.com/page1\nhttps://example.com/page2\nhttps://example.com/page3",
        height=200
    )
    
    if st.button("🔍 Analyze All URLs", type="primary"):
        urls = [u.strip() for u in urls_input.split('\n') if u.strip()]
        
        if not urls:
            st.error("Please enter at least one URL")
        else:
            results = []
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            for i, url in enumerate(urls):
                status_text.text(f"Analyzing {i+1}/{len(urls)}: {url}")
                progress_bar.progress((i + 1) / len(urls))
                
                try:
                    crawl_result = crawl_url(url)
                    if not crawl_result['error']:
                        content = extract_content(crawl_result['html'])
                        features = compute_features(content, content['text_content'])
                        result = score_page(url, content, features, DEFAULT_QUERIES)
                        results.append({
                            'URL': url,
                            'GEO Score': result['geo_score'],
                            'Retrievability': result['sub_scores']['retrievability'],
                            'Structure': result['sub_scores']['content_structure'],
                            'Citeability': result['sub_scores']['citeability'],
                            'Readability': result['sub_scores']['readability'],
                            'Metadata': result['sub_scores']['metadata_quality'],
                        })
                    else:
                        results.append({
                            'URL': url,
                            'GEO Score': 0,
                            'Error': crawl_result['error']
                        })
                except Exception as e:
                    results.append({
                        'URL': url,
                        'GEO Score': 0,
                        'Error': str(e)
                    })
            
            progress_bar.empty()
            status_text.empty()
            
            # Display results
            st.markdown("---")
            st.subheader("📊 Batch Results")
            
            df = pd.DataFrame(results)
            
            # Summary stats
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Total URLs", len(results))
            with col2:
                avg_score = df['GEO Score'].mean()
                st.metric("Average Score", f"{avg_score:.1f}")
            with col3:
                successful = len([r for r in results if 'Error' not in r])
                st.metric("Successful", f"{successful}/{len(results)}")
            
            st.dataframe(df, use_container_width=True)
            
            # Download button
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download Results as CSV",
                data=csv,
                file_name="geo_audit_results.csv",
                mime="text/csv"
            )

# Footer
st.markdown("---")
st.markdown(
    '<p style="text-align: center; color: #999;">'
    'GEO Auditor v0.1.0 | Open Source Project'
    '</p>',
    unsafe_allow_html=True
)
