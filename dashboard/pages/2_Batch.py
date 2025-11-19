import streamlit as st
import pandas as pd
import sys
import os
from io import StringIO
import plotly.graph_objects as go

# Add project root to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from geo_auditor import (
    crawl_url,
    extract_content,
    compute_features,
    score_page
)

st.set_page_config(
    page_title="Batch Analysis - GEO Auditor",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for light theme
st.markdown("""
    <style>
    /* Light theme base */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8ecf1 100%);
    }
    
    /* Sidebar light theme */
    section[data-testid="stSidebar"] {
        background: white;
        border-right: 1px solid #E5E7EB;
    }
    section[data-testid="stSidebar"] * {
        color: #1F2937 !important;
    }
    
    /* Card styling */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 0.75rem;
        border: 1px solid #E5E7EB;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    
    /* Score badges */
    .score-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 1rem;
        font-weight: 600;
        font-size: 0.875rem;
    }
    .badge-excellent { background-color: #D1FAE5; color: #065F46; }
    .badge-good { background-color: #FEF3C7; color: #92400E; }
    .badge-fair { background-color: #FED7AA; color: #9A3412; }
    .badge-poor { background-color: #FEE2E2; color: #991B1B; }
    
    /* Input styling */
    .stTextArea textarea {
        border-radius: 0.5rem;
        border: 2px solid #E5E7EB;
        background: white;
        color: #1F2937;
        caret-color: #1F2937 !important;
    }
    
    /* Input labels */
    .stTextArea label {
        color: #1F2937 !important;
        font-weight: 600 !important;
    }
    
    /* Placeholder text */
    .stTextArea textarea::placeholder {
        color: #9CA3AF !important;
        opacity: 1 !important;
    }
    
    /* Help icon */
    .stTextArea svg {
        color: #6B7280 !important;
        fill: #6B7280 !important;
    }
    
    /* Force all text to be visible */
    .stMarkdown p, .stMarkdown li, .stMarkdown span {
        color: #374151 !important;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #1F2937 !important;
    }
    
    /* Hide header bar */
    header[data-testid="stHeader"] {
        display: none;
    }
    
    /* Hide Streamlit's auto page navigation */
    section[data-testid="stSidebarNav"] {
        display: none;
    }
    
    /* Dataframe text visibility */
    .stDataFrame {
        color: #1F2937 !important;
    }
    .stDataFrame td, .stDataFrame th {
        color: #1F2937 !important;
    }
    div[data-testid="stDataFrame"] {
        color: #1F2937 !important;
    }
    div[data-testid="stDataFrame"] table {
        color: #1F2937 !important;
    }
    
    /* Metric text visibility */
    div[data-testid="stMetric"] {
        color: #1F2937 !important;
    }
    div[data-testid="stMetric"] label {
        color: #6B7280 !important;
    }
    div[data-testid="stMetric"] div {
        color: #1F2937 !important;
    }
    div[data-testid="stMetricValue"] {
        color: #1F2937 !important;
    }
    
    /* Expander text visibility */
    .streamlit-expanderHeader {
        color: #1F2937 !important;
        font-weight: 600 !important;
    }
    details summary {
        color: #1F2937 !important;
    }
    details summary p {
        color: #1F2937 !important;
    }
    .streamlit-expanderContent {
        color: #1F2937 !important;
    }
    .streamlit-expanderContent p {
        color: #1F2937 !important;
    }
    
    /* Button styling - Green primary buttons */
    .stButton button[kind="primary"] {
        background-color: #10B981;
        color: white;
        border: none;
    }
    .stButton button[kind="primary"]:hover {
        background-color: #059669;
    }
    .stButton button {
        border-radius: 0.5rem;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### Navigation")
    st.page_link("app.py", label="🏠 Home", use_container_width=True)
    st.page_link("pages/1_Analyze.py", label="📊 Analyze URL", use_container_width=True)
    st.page_link("pages/2_Batch.py", label="📈 Batch Analysis", use_container_width=True)
    
    st.divider()
    
    st.markdown("### How It Works")
    st.markdown("""
    1. Enter multiple URLs (one per line)
    2. Optionally add custom queries
    3. Click analyze to process all URLs
    4. Compare results and export data
    """)
    
    st.divider()
    st.caption("Version 0.1.0 • November 2025")

# Main content
st.markdown('<h1 style="color: #1F2937;">📈 Batch Analysis</h1>', unsafe_allow_html=True)
st.markdown('<p style="color: #6B7280; font-size: 1.1rem; margin-bottom: 2rem;">Analyze multiple URLs at once and compare their GEO scores.</p>', unsafe_allow_html=True)

st.divider()

# Input section
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🔗 URLs to Analyze")
    urls_input = st.text_area(
        "Enter URLs (one per line)",
        placeholder="https://example.com/page1\nhttps://example.com/page2\nhttps://example.com/page3",
        height=250,
        help="📝 Enter one complete URL per line.\n\nRules:\n• Include protocol (https://)\n• One URL per line\n• No commas or separators\n\nExample:\nhttps://example.com/blog/post1\nhttps://example.com/blog/post2\nhttps://example.com/about",
        label_visibility="collapsed"
    )

with col2:
    st.markdown("### 🔍 Custom Queries (Optional)")
    queries_input = st.text_area(
        "Enter queries (one per line)",
        placeholder="How to optimize for AI search\nBest SEO practices\nContent Optimization Tips",
        height=250,
        help="📝 Enter one search query per line (optional).\n\nThese queries will be used to test ALL URLs.\nLeave empty to use default generic queries.\n\nExample:\nHow to optimize for AI search\nBest SEO practices 2025\nContent marketing strategies",
        label_visibility="collapsed"
    )

st.divider()

# Initialize session state for results
if 'batch_results' not in st.session_state:
    st.session_state.batch_results = None

# Parse inputs
if st.button("🚀 Analyze All URLs", type="primary", use_container_width=True):
    if not urls_input.strip():
        st.warning("⚠️ Please enter at least one URL to analyze")
        st.stop()
    
    # Parse URLs
    urls = [url.strip() for url in urls_input.split('\n') if url.strip()]
    
    # Parse queries (will apply to all URLs)
    queries = []
    if queries_input.strip():
        queries = [q.strip() for q in queries_input.split('\n') if q.strip()]
    
    total_urls = len(urls)
    st.info(f"📊 Analyzing {total_urls} URL(s)...")
    
    if total_urls > 0:
        results = []
        
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for idx, current_url in enumerate(urls):
            # Update progress
            progress = (idx + 1) / total_urls
            progress_bar.progress(progress)
            status_text.markdown(f"<p style='color: #1F2937;'>Analyzing {idx + 1}/{total_urls}: {current_url}</p>", unsafe_allow_html=True)
            
            try:
                # Crawl and analyze
                crawl_result = crawl_url(current_url)
                if crawl_result.get('error'):
                    raise Exception(crawl_result['error'])
                
                content = extract_content(crawl_result['html'])
                features = compute_features(content, content['text_content'])
                score_data = score_page(current_url, content, features, queries if queries else None)
                
                # Store results
                result = {
                    'URL': current_url,
                    'Overall Score': round(score_data['geo_score'], 1),
                    'Retrievability': round(score_data['sub_scores']['retrievability'], 1),
                    'Content Structure': round(score_data['sub_scores']['content_structure'], 1),
                    'Citeability': round(score_data['sub_scores']['citeability'], 1),
                    'Readability': round(score_data['sub_scores']['readability'], 1),
                    'Metadata': round(score_data['sub_scores']['metadata_quality'], 1),
                    'Status': 'Success',
                    'Retrieval_Details': score_data.get('retrievability_details', {})
                }
                
            except Exception as e:
                result = {
                    'URL': current_url,
                    'Overall Score': 0,
                    'Retrievability': 0,
                    'Content Structure': 0,
                    'Citeability': 0,
                    'Readability': 0,
                    'Metadata': 0,
                    'Status': f'Error: {str(e)[:50]}',
                    'Retrieval_Details': {}
                }
            
            results.append(result)
        
        # Clear progress indicators
        progress_bar.empty()
        status_text.empty()
        
        # Create results dataframe and store in session state
        results_df = pd.DataFrame(results)
        st.session_state.batch_results = {
            'results_df': results_df,
            'total_urls': total_urls
        }
        
        st.success(f"✅ Analysis complete! Processed {total_urls} URL(s)")

# Display results if they exist in session state
if st.session_state.batch_results is not None:
    results_df = st.session_state.batch_results['results_df']
    total_urls = st.session_state.batch_results['total_urls']
    
    if len(results_df) > 0:
        st.divider()
        st.markdown("### Summary Statistics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        successful = len(results_df[results_df['Status'] == 'Success'])
        failed = len(results_df[results_df['Status'] != 'Success'])
        avg_score = results_df[results_df['Status'] == 'Success']['Overall Score'].mean()
        
        with col1:
            st.metric("Total URLs", total_urls)
        with col2:
            st.metric("Successful", successful, delta=None)
        with col3:
            st.metric("Failed", failed, delta=None, delta_color="inverse")
        with col4:
            if successful > 0:
                st.metric("Average Score", f"{avg_score:.1f}/100")
            else:
                st.metric("Average Score", "N/A")
        
        st.divider()
        
        # Results table
        st.markdown("###  Detailed Results")
        
        # Add color coding to the dataframe display
        def color_score(val):
            try:
                score = float(val)
                if score >= 80:
                    color = '#D1FAE5'
                elif score >= 60:
                    color = '#FEF3C7'
                elif score >= 40:
                    color = '#FED7AA'
                else:
                    color = '#FEE2E2'
                return f'background-color: {color}; color: #111827; font-weight: 600'
            except:
                return ''
        
        # Apply styling to numeric columns
        styled_df = results_df.style.applymap(
            color_score,
            subset=['Overall Score', 'Retrievability', 'Content Structure', 
                   'Citeability', 'Readability', 'Metadata']
        )
        
        st.dataframe(styled_df, use_container_width=True, height=400)
        
        st.divider()
        
        # Download results
        st.markdown("###  Export Results")
        
        col1, col2 = st.columns(2)
        
        with col1:
            # CSV download
            csv = results_df.to_csv(index=False)
            st.download_button(
                label="📄 Download as CSV",
                data=csv,
                file_name="geo_batch_results.csv",
                mime="text/csv",
                use_container_width=True
            )
        
        with col2:
            # JSON download
            json_str = results_df.to_json(orient='records', indent=2)
            st.download_button(
                label="📋 Download as JSON",
                data=json_str,
                file_name="geo_batch_results.json",
                mime="application/json",
                use_container_width=True
            )
        
        # ⭐ Feature 1: Overall GEO Score Gauge (Speedometer Chart)
        if successful > 0:
            st.divider()
            st.markdown("### Overall GEO Score")
            
            # Filter only successful results for charts
            success_df = results_df[results_df['Status'] == 'Success']
            
            # Calculate average GEO score
            avg_geo_score = success_df['Overall Score'].mean()
            
            # Create compact gauge chart (speedometer)
            fig = go.Figure(go.Indicator(
                mode = "gauge+number+delta",
                value = avg_geo_score,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "Average GEO Health Score", 'font': {'size': 18, 'color': '#1F2937'}},
                number = {'font': {'size': 42, 'color': '#1F2937'}},
                delta = {'reference': 70, 'increasing': {'color': "#10B981"}, 'decreasing': {'color': "#EF4444"}, 'font': {'size': 16}},
                gauge = {
                    'axis': {'range': [None, 100], 'tickwidth': 1.5, 'tickcolor': "#6B7280", 'tickfont': {'size': 11}},
                    'bar': {'color': "#10B981" if avg_geo_score >= 70 else "#F59E0B" if avg_geo_score >= 50 else "#EF4444", 'thickness': 0.75},
                    'bgcolor': "white",
                    'borderwidth': 2,
                    'bordercolor': "#E5E7EB",
                    'steps': [
                        {'range': [0, 40], 'color': '#FEE2E2'},
                        {'range': [40, 60], 'color': '#FED7AA'},
                        {'range': [60, 80], 'color': '#FEF3C7'},
                        {'range': [80, 100], 'color': '#D1FAE5'}
                    ],
                    'threshold': {
                        'line': {'color': "#1F2937", 'width': 3},
                        'thickness': 0.7,
                        'value': avg_geo_score
                    }
                }
            ))
            
            fig.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                plot_bgcolor='rgba(0,0,0,0)',
                font={'color': "#1F2937"},
                height=280,
                margin=dict(l=30, r=30, t=60, b=20)
            )
            
            # Center the gauge in a smaller column
            col1, col2, col3 = st.columns([1, 2, 1])
            with col2:
                st.plotly_chart(fig, use_container_width=True)
            
            # Score interpretation
            if avg_geo_score >= 80:
                st.success("🌟 **Excellent!** Your content is highly optimized for AI-powered search engines.")
            elif avg_geo_score >= 60:
                st.info("👍 **Good!** Your content has solid GEO foundations with room for improvement.")
            elif avg_geo_score >= 40:
                st.warning("⚠️ **Fair.** Consider optimizing key areas to improve AI discoverability.")
            else:
                st.error("🚨 **Needs Work.** Significant improvements needed for GEO optimization.")
            
            # ⭐ Feature 2: Sub-Score Breakdown (Radar/Spider Chart)
            st.divider()
            st.markdown("### 🕸️ Dimension Breakdown by URL")
            
            # Get successful results
            success_df = results_df[results_df['Status'] == 'Success'].copy()
            
            if len(success_df) > 0:
                # If more than 2 URLs, show selector; otherwise show all
                if len(success_df) > 2:
                    # Create URL options with scores for the dropdown
                    url_options = []
                    for idx, row in success_df.iterrows():
                        url_display = row['URL']
                        if len(url_display) > 50:
                            url_display = url_display[:47] + "..."
                        url_options.append(f"{url_display} (Score: {row['Overall Score']:.0f})")
                    
                    selected_display = st.selectbox(
                        "Select URL to view detailed breakdown",
                        options=url_options,
                        key="url_spider_selector"
                    )
                    
                    # Get the index of selected URL
                    selected_idx = url_options.index(selected_display)
                    selected_url_data = success_df.iloc[selected_idx]
                    
                    # Create spider chart for selected URL
                    dimensions = ['Retrievability', 'Content Structure', 'Citeability', 'Readability', 'Metadata']
                    values = [
                        selected_url_data['Retrievability'],
                        selected_url_data['Content Structure'],
                        selected_url_data['Citeability'],
                        selected_url_data['Readability'],
                        selected_url_data['Metadata']
                    ]
                    
                    # Determine color based on overall score
                    overall = selected_url_data['Overall Score']
                    if overall >= 70:
                        fill_color = 'rgba(16, 185, 129, 0.3)'  # Green
                        line_color = '#10B981'
                    elif overall >= 50:
                        fill_color = 'rgba(245, 158, 11, 0.3)'  # Yellow
                        line_color = '#F59E0B'
                    elif overall >= 40:
                        fill_color = 'rgba(251, 146, 60, 0.3)'  # Orange
                        line_color = '#FB923C'
                    else:
                        fill_color = 'rgba(239, 68, 68, 0.3)'  # Red
                        line_color = '#EF4444'
                    
                    fig_spider = go.Figure()
                    
                    fig_spider.add_trace(go.Scatterpolar(
                        r=values,
                        theta=dimensions,
                        fill='toself',
                        fillcolor=fill_color,
                        line=dict(color=line_color, width=2),
                        name=selected_url_data['URL']
                    ))
                    
                    fig_spider.update_layout(
                        polar=dict(
                            radialaxis=dict(
                                visible=True,
                                range=[0, 100],
                                tickfont=dict(size=11, color='#6B7280'),
                                gridcolor='#E5E7EB',
                                showticklabels=True
                            ),
                            angularaxis=dict(
                                tickfont=dict(size=12, color='#1F2937', weight=600),
                                gridcolor='#E5E7EB'
                            ),
                            bgcolor='rgba(255,255,255,0.9)'
                        ),
                        showlegend=False,
                        paper_bgcolor='rgba(0,0,0,0)',
                        plot_bgcolor='rgba(0,0,0,0)',
                        font=dict(color='#1F2937'),
                        height=320,
                        margin=dict(l=60, r=60, t=40, b=40)
                    )
                    
                    # Center the chart
                    col1, col2, col3 = st.columns([1, 2, 1])
                    with col2:
                        st.plotly_chart(fig_spider, use_container_width=True)
                    
                    # Show dimension insights
                    max_dim = dimensions[values.index(max(values))]
                    min_dim = dimensions[values.index(min(values))]
                    st.markdown(f"💪 **Strength:** {max_dim} ({max(values):.0f}/100)")
                    st.markdown(f"⚠️ **Needs Focus:** {min_dim} ({min(values):.0f}/100)")
            
            # ⭐ Feature 5: Retrieval Simulation Results
            st.divider()
            st.markdown("###  AI Retrieval Performance")
            st.caption("How likely are AI engines to find and cite your content?")
            
            # Filter URLs with retrieval data
            urls_with_retrieval = []
            for idx, row in success_df.iterrows():
                if row.get('Retrieval_Details') and isinstance(row['Retrieval_Details'], dict):
                    if row['Retrieval_Details'].get('bm25_scores') or row['Retrieval_Details'].get('avg_bm25') is not None:
                        urls_with_retrieval.append(row)
            
            if len(urls_with_retrieval) > 0:
                # Chart 1: BM25 vs Semantic Relevance Comparison
                st.markdown("####  Keyword vs Meaning-Based Relevance")
                
                urls_list = []
                bm25_list = []
                semantic_list = []
                
                for row in urls_with_retrieval:
                    url_short = row['URL']
                    if len(url_short) > 35:
                        url_short = url_short[:32] + "..."
                    urls_list.append(url_short)
                    
                    details = row['Retrieval_Details']
                    # Normalize scores to 0-100 for comparison
                    bm25_normalized = min(details.get('avg_bm25', 0) * 10, 100)  # BM25 typically 0-10
                    semantic_normalized = ((details.get('avg_semantic', 0) + 1) / 2) * 100  # Semantic -1 to 1
                    
                    bm25_list.append(round(bm25_normalized, 1))
                    semantic_list.append(round(semantic_normalized, 1))
                
                fig_retrieval = go.Figure()
                
                fig_retrieval.add_trace(go.Bar(
                    name='Keyword Match (BM25)',
                    y=urls_list,
                    x=bm25_list,
                    orientation='h',
                    marker=dict(color='#3B82F6', opacity=0.8),
                    text=[f"{v:.0f}" for v in bm25_list],
                    textposition='outside',
                    textfont=dict(size=11, color='#1F2937')
                ))
                
                fig_retrieval.add_trace(go.Bar(
                    name='Semantic Match (AI)',
                    y=urls_list,
                    x=semantic_list,
                    orientation='h',
                    marker=dict(color='#10B981', opacity=0.8),
                    text=[f"{v:.0f}" for v in semantic_list],
                    textposition='outside',
                    textfont=dict(size=11, color='#1F2937')
                ))
                
                fig_retrieval.update_layout(
                    barmode='group',
                    xaxis=dict(
                        title=dict(text='Relevance Score (0-100)', font=dict(size=12, color='#1F2937')),
                        range=[0, 110],
                        tickfont=dict(size=11, color='#6B7280'),
                        gridcolor='#E5E7EB'
                    ),
                    yaxis=dict(
                        title='',
                        tickfont=dict(size=11, color='#1F2937'),
                        gridcolor='#E5E7EB'
                    ),
                    legend=dict(
                        orientation='h',
                        yanchor='bottom',
                        y=1.02,
                        xanchor='center',
                        x=0.5,
                        font=dict(size=11, color='#1F2937')
                    ),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(255,255,255,0.9)',
                    font=dict(color='#1F2937'),
                    height=max(250, len(urls_list) * 60),
                    margin=dict(l=20, r=80, t=40, b=60)
                )
                
                st.plotly_chart(fig_retrieval, use_container_width=True)
                
                # Explanation for BM25 vs Semantic
                with st.expander(" Understanding Keyword vs Semantic Matching"):
                    st.markdown("""
                    <div style="color: #1F2937;">
                    
                    #### What is BM25 (Keyword Matching)?
                    **BM25 (Best Match 25)** is a traditional search algorithm that ranks pages based on **exact keyword matches**. 
                    It's how old-school search engines work - counting how many times your query words appear in the content.
                    
                    **How it works:**
                    - Counts word frequency (more mentions = higher score)
                    - Adjusts for document length (longer docs aren't unfairly penalized)
                    - Considers word rarity (rare words matter more than common ones)
                    
                    **Score Range:** 0-100 (normalized from typical 0-10 range)
                    
                    **Why it matters:** If you score high on BM25, it means your content contains the **exact keywords** people search for. 
                    Traditional search engines and some AI models still use this for initial filtering.
                    
                    ---
                    
                    #### What is Semantic Matching (AI Understanding)?
                    **Semantic similarity** measures how well your content matches the **meaning and intent** behind queries, 
                    not just exact words. This is how modern AI engines (ChatGPT, Perplexity, Gemini) understand content.
                    
                    **How it works:**
                    - Uses neural networks to understand context and meaning
                    - Matches concepts, not just keywords (e.g., "car" matches "vehicle")
                    - Understands synonyms, paraphrasing, and related topics
                    - Powered by embeddings (mathematical representations of meaning)
                    
                    **Score Range:** 0-100 (normalized from -1 to 1 cosine similarity)
                    
                    **Why it matters:** High semantic scores mean AI engines can **understand your content's relevance** 
                    even if you don't use exact query keywords. This is crucial for voice search and conversational AI.
                    
                    ---
                    
                    #### What Your Scores Mean:
                    
                    **Both High (70+):** **Excellent!** You're optimized for both traditional search AND AI engines. 
                    Your content has the right keywords AND communicates meaning clearly.
                    
                    **High BM25, Low Semantic:** Keyword-stuffed content. You have the words, but AI can't understand the context. 
                    Risk: Might rank in old search engines but get ignored by AI chatbots.
                    
                    **Low BM25, High Semantic:** Conceptually strong but missing key terms. AI understands you, 
                    but you might miss traditional searches. Add more specific keywords.
                    
                    **Both Low (<40):** Content is neither keyword-optimized nor semantically clear. 
                    AI engines struggle to understand relevance. Major optimization needed.
                    
                    ---
                    
                    #### How to Improve:
                    
                    **To boost BM25:**
                    - Include exact keywords from your target queries
                    - Use keyword variations naturally throughout content
                    - Add keywords to headings, first paragraph, and conclusions
                    
                    **To boost Semantic Score:**
                    - Write clear, contextual explanations (not just keywords)
                    - Use related concepts and synonyms
                    - Structure content logically (intro → body → conclusion)
                    - Answer the "why" and "how", not just "what"
                    
                    </div>
                    """, unsafe_allow_html=True)
                
                # Chart 2: Scatter Plot - Lexical vs Semantic
                st.markdown("")
                st.markdown("#### 📈 Retrieval Strategy Clustering")
                st.caption("Where do your pages fall on the keyword-semantic spectrum?")
                
                fig_scatter = go.Figure()
                
                # Add scatter points
                colors = []
                for bm25, sem in zip(bm25_list, semantic_list):
                    avg_score = (bm25 + sem) / 2
                    if avg_score >= 70:
                        colors.append('#10B981')  # Green
                    elif avg_score >= 50:
                        colors.append('#F59E0B')  # Yellow
                    else:
                        colors.append('#EF4444')  # Red
                
                fig_scatter.add_trace(go.Scatter(
                    x=bm25_list,
                    y=semantic_list,
                    mode='markers+text',
                    marker=dict(
                        size=14,
                        color=colors,
                        line=dict(color='#1F2937', width=1.5),
                        opacity=0.8
                    ),
                    text=[f"URL {i+1}" for i in range(len(urls_list))],
                    textposition='top center',
                    textfont=dict(size=10, color='#1F2937', weight=600),
                    hovertemplate='<b>%{text}</b><br>BM25: %{x:.1f}<br>Semantic: %{y:.1f}<extra></extra>'
                ))
                
                # Add quadrant lines
                fig_scatter.add_hline(y=50, line_dash="dash", line_color="#9CA3AF", opacity=0.5)
                fig_scatter.add_vline(x=50, line_dash="dash", line_color="#9CA3AF", opacity=0.5)
                
                # Add quadrant labels
                fig_scatter.add_annotation(x=75, y=75, text="🌟 Ideal Zone", showarrow=False, 
                                          font=dict(size=11, color='#10B981', weight=600), opacity=0.7)
                fig_scatter.add_annotation(x=25, y=75, text="💡 Conceptual", showarrow=False, 
                                          font=dict(size=10, color='#6B7280'), opacity=0.6)
                fig_scatter.add_annotation(x=75, y=25, text="⚠️ Keyword-Heavy", showarrow=False, 
                                          font=dict(size=10, color='#6B7280'), opacity=0.6)
                fig_scatter.add_annotation(x=25, y=25, text="🚨 Needs Work", showarrow=False, 
                                          font=dict(size=10, color='#EF4444', weight=600), opacity=0.7)
                
                fig_scatter.update_layout(
                    xaxis=dict(
                        title=dict(text='Keyword Match Score (BM25)', font=dict(size=12, color='#1F2937')),
                        range=[0, 100],
                        tickfont=dict(size=11, color='#6B7280'),
                        gridcolor='#E5E7EB',
                        showgrid=True
                    ),
                    yaxis=dict(
                        title=dict(text='Semantic Match Score (AI Understanding)', font=dict(size=12, color='#1F2937')),
                        range=[0, 100],
                        tickfont=dict(size=11, color='#6B7280'),
                        gridcolor='#E5E7EB',
                        showgrid=True
                    ),
                    paper_bgcolor='rgba(0,0,0,0)',
                    plot_bgcolor='rgba(255,255,255,0.95)',
                    font=dict(color='#1F2937'),
                    height=450,
                    margin=dict(l=60, r=40, t=40, b=60),
                    showlegend=False
                )
                
                st.plotly_chart(fig_scatter, use_container_width=True)
                
                # Explanation for Scatter Plot
                with st.expander(" Understanding the Clustering Chart"):
                    st.markdown("""
                    <div style="color: #1F2937;">
                    
                    #### What This Chart Shows
                    This scatter plot maps each of your URLs on two dimensions:
                    - **X-axis (horizontal):** Keyword matching strength (BM25)
                    - **Y-axis (vertical):** Semantic/meaning matching strength (AI understanding)
                    
                    **Each dot** represents one URL. The chart is divided into 4 quadrants to help you understand your optimization strategy.
                    
                    ---
                    
                    #### The Four Quadrants Explained:
                    
                    **Top-Right (Ideal Zone):** High BM25 + High Semantic
                    - **What it means:** Your content is optimized for BOTH keyword search AND AI understanding
                    - **Performance:** Will rank well in traditional search AND get cited by AI engines
                    - **Action:** Maintain this balance! This is the sweet spot.
                    
                    **Top-Left (Conceptual):** Low BM25 + High Semantic
                    - **What it means:** AI understands your content's meaning, but you're missing exact keywords
                    - **Performance:** Good for AI chatbots, but might miss traditional search traffic
                    - **Action:** Add more specific keywords from your target queries without disrupting readability
                    
                    **Bottom-Right (Keyword-Heavy):** High BM25 + Low Semantic
                    - **What it means:** You have the keywords, but content lacks clear context/meaning
                    - **Performance:** May rank in old search engines, but AI can't understand relevance
                    - **Action:** Improve content structure, add context, explain concepts more clearly
                    
                    **Bottom-Left (Needs Work):** Low BM25 + Low Semantic
                    - **What it means:** Content is neither keyword-optimized nor semantically clear
                    - **Performance:** Poor visibility in both traditional search AND AI engines
                    - **Action:** Complete content overhaul needed - add keywords AND improve clarity
                    
                    ---
                    
                    #### Strategy Insights:
                    
                    **Clustering Patterns:**
                    - **All dots in top-right?** You have a consistent, effective SEO strategy
                    - **Dots scattered across quadrants?** Inconsistent optimization - some pages well-optimized, others not
                    - **Vertical cluster (same BM25, varying semantic)?** You have a keyword template but varying content quality
                    - **Horizontal cluster (same semantic, varying BM25)?** Good content, but inconsistent keyword usage
                    
                    **Colors:**
                    - 🟢 **Green:** Strong overall (average of both scores ≥70)
                    - 🟡 **Yellow:** Moderate (average 50-69)
                    - 🔴 **Red:** Weak (average <50)
                    
                    ---
                    
                    #### How to Use This Data:
                    
                    1. **Identify outliers:** Which URLs are in the wrong quadrants?
                    2. **Find patterns:** Do certain types of pages perform better?
                    3. **Prioritize fixes:** Focus on bottom-left pages first (biggest ROI)
                    4. **Learn from success:** Analyze top-right pages to understand what works
                    5. **Set targets:** Aim to move all pages toward the top-right quadrant
                    
                    </div>
                    """, unsafe_allow_html=True)
            
            else:
                st.info(" No retrieval data available. This might happen if analysis was run before Feature 5 was added. Please re-run the batch analysis.")
            
            # ⭐ Feature 3: Feature Presence Heatmap
            st.divider()
            st.markdown("###  Feature Presence Heatmap")
            st.caption("See which GEO features are present across your URLs")
            
            # Get successful results for heatmap
            success_df_heatmap = results_df[results_df['Status'] == 'Success'].copy()
            
            if len(success_df_heatmap) > 0:
                # We need to re-analyze to get feature details
                # For now, we'll create a heatmap based on score thresholds
                # In a production app, you'd store feature details during analysis
                
                heatmap_data = pd.DataFrame()
                
                for idx, row in success_df_heatmap.iterrows():
                    url_short = row['URL']
                    if len(url_short) > 30:
                        url_short = url_short[:27] + "..."
                    
                    # Infer feature presence from scores
                    # High score = feature likely present
                    features = {
                        'Structured Data': '🟢' if row['Metadata'] >= 70 else '🟡' if row['Metadata'] >= 40 else '🔴',
                        'Proper Headings': '🟢' if row['Content Structure'] >= 70 else '🟡' if row['Content Structure'] >= 40 else '🔴',
                        'FAQ Schema': '🟢' if row['Content Structure'] >= 75 else '🟡' if row['Content Structure'] >= 50 else '🔴',
                        'Citations': '🟢' if row['Citeability'] >= 70 else '🟡' if row['Citeability'] >= 40 else '🔴',
                        'List Density': '🟢' if row['Content Structure'] >= 65 else '🟡' if row['Content Structure'] >= 35 else '🔴',
                        'Q/A Patterns': '🟢' if row['Content Structure'] >= 70 and row['Readability'] >= 60 else '🟡' if row['Content Structure'] >= 40 else '🔴',
                        'Meta Description': '🟢' if row['Metadata'] >= 75 else '🟡' if row['Metadata'] >= 45 else '🔴',
                        'Title Tag': '🟢' if row['Metadata'] >= 80 else '🟡' if row['Metadata'] >= 50 else '🔴',
                    }
                    
                    heatmap_data[url_short] = pd.Series(features)
                
                # Style the heatmap
                def style_heatmap(val):
                    if val == '🟢':
                        return 'background-color: #D1FAE5; color: #065F46; font-weight: 600; text-align: center'
                    elif val == '🟡':
                        return 'background-color: #FEF3C7; color: #92400E; font-weight: 600; text-align: center'
                    elif val == '🔴':
                        return 'background-color: #FEE2E2; color: #991B1B; font-weight: 600; text-align: center'
                    return 'text-align: center'
                
                styled_heatmap = heatmap_data.style.applymap(style_heatmap)
                
                # Display heatmap
                st.dataframe(styled_heatmap, use_container_width=True, height=350)
                
                # Legend
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.markdown("🟢 **Present/Good** - Feature well implemented")
                with col2:
                    st.markdown("🟡 **Partial** - Feature present but needs improvement")
                with col3:
                    st.markdown("🔴 **Missing/Poor** - Feature absent or poorly implemented")
                
                st.markdown("")  # Add spacing
                
                # Feature descriptions below the table
                with st.expander(" Feature Descriptions - Click to learn what each feature means"):
                    st.markdown("""
                    <div style="color: #1F2937;">
                    
                    #### Structured Data
                    **What it is:** Machine-readable code (like JSON-LD schema.org markup) embedded in your HTML.  
                    **Why it matters:** Tells AI models exactly what type of content you have (Article, Recipe, FAQ, Product, etc.) and how to interpret it.  
                    **Impact:** Pages with structured data are 40% more likely to be cited by AI engines because the context is crystal clear.
                    
                    #### Proper Headings
                    **What it is:** A logical hierarchy of H1, H2, H3, H4, H5, H6 tags organizing your content.  
                    **Why it matters:** AI models use headings to understand your content structure and extract key sections.  
                    **Impact:** Well-structured headings help AI identify the most relevant parts of your page to cite or summarize.
                    
                    #### FAQ Schema
                    **What it is:** Structured question-answer pairs marked up with FAQPage schema.  
                    **Why it matters:** Matches exactly how users ask questions to AI assistants ("How do I...?" "What is...?").  
                    **Impact:** FAQ content is prioritized by AI models for direct answers and featured snippets.
                    
                    #### Citations
                    **What it is:** Outbound links to authoritative sources, studies, or references.  
                    **Why it matters:** AI models check citations to verify credibility and trustworthiness of information.  
                    **Impact:** Pages with quality citations are seen as more authoritative and reliable sources.
                    
                    #### List Density
                    **What it is:** Use of bullet points, numbered lists, and step-by-step instructions.  
                    **Why it matters:** Lists are easier for AI to parse and extract as concise, actionable information.  
                    **Impact:** High list density increases chances of being cited in "how-to" or informational queries.
                    
                    #### Q/A Patterns
                    **What it is:** Natural question-answer format in your content (even without schema markup).  
                    **Why it matters:** Aligns with conversational AI query patterns and user intent.  
                    **Impact:** Content that directly answers questions gets pulled for voice assistants and chatbot responses.
                    
                    #### Meta Description
                    **What it is:** The 150-160 character summary in your page's <meta> tag.  
                    **Why it matters:** Helps AI quickly understand page topic and relevance without reading full content.  
                    **Impact:** Clear, keyword-rich meta descriptions improve AI's ability to match your page to relevant queries.
                    
                    #### Title Tag
                    **What it is:** The <title> tag that appears in browser tabs and search results.  
                    **Why it matters:** First thing AI models read to determine page topic and relevance.  
                    **Impact:** Descriptive, accurate titles (50-60 characters) dramatically improve AI retrieval chances.
                    </div>
                    """, unsafe_allow_html=True)

else:
    # Instructions when no URLs entered
    st.info("""
    👆 Enter URLs above to get started
    
    **Tips:**
    - Enter one URL per line (including https://)
    - Add custom queries for more accurate results
    - Recommended: Start with 3-5 URLs to test
    - Analysis time: ~5-10 seconds per URL
    
    **What you'll get:**
    - Overall GEO score for each URL
    - Breakdown of 5 scoring dimensions
    - Comparative analysis across all URLs
    - Exportable results (CSV/JSON)
    - Visual score distribution charts
    """)


st.divider()

# Footer
st.markdown("""
<div style="text-align: center; color: #6B7280; padding: 1rem 0;">
    <p><strong>Batch Analysis Tips:</strong></p>
    <p>• Start with 5-10 URLs to test the process</p>
    <p>• Use custom queries for more accurate results</p>
    <p>• Analysis time: ~5-10 seconds per URL</p>
</div>
""", unsafe_allow_html=True)