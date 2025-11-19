import streamlit as st
import pandas as pd
import sys
import os
import plotly.graph_objects as go

# Add project root to path for imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from geo_auditor import (
    crawl_url,
    extract_content,
    compute_features,
    score_page,
    generate_suggestions
)

st.set_page_config(
    page_title="Analyze URL - GEO Auditor",
    page_icon="📊",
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
    section[data-testid="stSidebar"] .stMarkdown {
        color: #1F2937;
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
    .stTextInput input, .stTextArea textarea {
        border-radius: 0.5rem;
        border: 2px solid #E5E7EB;
        background: white;
        color: #1F2937;
        caret-color: #1F2937 !important;
    }
    
    /* Input labels */
    .stTextInput label, .stTextArea label {
        color: #1F2937 !important;
        font-weight: 600 !important;
    }
    
    /* Placeholder text */
    .stTextInput input::placeholder, .stTextArea textarea::placeholder {
        color: #9CA3AF !important;
        opacity: 1 !important;
    }
    
    /* Help icon */
    .stTextInput svg, .stTextArea svg {
        color: #6B7280 !important;
        fill: #6B7280 !important;
    }
    
    /* Checkbox styling */
    .stCheckbox {
        color: #1F2937 !important;
    }
    .stCheckbox label {
        color: #1F2937 !important;
        font-weight: 500 !important;
    }
    .stCheckbox label span {
        color: #1F2937 !important;
    }
    .stCheckbox label p {
        color: #1F2937 !important;
    }
    .stCheckbox div[data-testid="stMarkdownContainer"] p {
        color: #1F2937 !important;
    }
    .stCheckbox svg {
        color: #6B7280 !important;
    }
    /* Force checkbox text to be visible */
    div[data-baseweb="checkbox"] + div {
        color: #1F2937 !important;
    }
    [data-testid="stCheckbox"] label {
        color: #1F2937 !important;
    }
    [data-testid="stCheckbox"] p {
        color: #1F2937 !important;
    }
    
    /* Warning message visibility */
    .stAlert {
        color: #92400E !important;
    }
    .stAlert p {
        color: #92400E !important;
    }
    div[data-testid="stNotification"] {
        color: #92400E !important;
    }
    div[data-testid="stNotification"] p {
        color: #92400E !important;
    }
    
    /* Force all text to be visible */
    .stMarkdown p, .stMarkdown li, .stMarkdown span {
        color: #374151 !important;
    }
    h1, h2, h3, h4, h5, h6 {
        color: #1F2937 !important;
    }
    
    /* Metric text visibility */
    div[data-testid="stMetric"] {
        color: #1F2937 !important;
    }
    div[data-testid="stMetric"] label {
        color: #1F2937 !important;
        font-weight: 600 !important;
    }
    div[data-testid="stMetric"] div {
        color: #1F2937 !important;
    }
    div[data-testid="stMetricValue"] {
        color: #1F2937 !important;
    }
    div[data-testid="stMetricLabel"] {
        color: #1F2937 !important;
    }
    
    /* Expander text visibility */
    details summary {
        color: #1F2937 !important;
    }
    details summary p {
        color: #1F2937 !important;
    }
    div[data-testid="stExpander"] {
        color: #1F2937 !important;
    }
    div[data-testid="stExpander"] p {
        color: #1F2937 !important;
    }
    div[data-testid="stExpander"] label {
        color: #1F2937 !important;
    }
    div[data-testid="stExpander"] div {
        color: #1F2937 !important;
    }
    /* Expander summary text */
    summary {
        color: #1F2937 !important;
        font-weight: 600 !important;
    }
    summary * {
        color: #1F2937 !important;
    }
    
    /* Progress bar label */
    div[data-testid="stProgress"] {
        color: #1F2937 !important;
    }
    
    /* All markdown content inside expanders */
    details div {
        color: #1F2937 !important;
    }
    details p {
        color: #1F2937 !important;
    }
    details strong {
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
    
    st.markdown("### Tips")
    st.markdown("""
    **Custom Queries**
    
    Test against specific questions users might ask:
    - "how to [topic]"
    - "what is [concept]"
    - "best practices for [task]"
    """)
    
    st.divider()
    st.caption("Version 0.1.0 • November 2025")

# Main content
st.markdown('<h1 style="color: #1F2937;">📊 Analyze Your Webpage</h1>', unsafe_allow_html=True)
st.markdown('<p style="color: #6B7280; font-size: 1.1rem; margin-bottom: 2rem;">Enter a URL to assess its Generative Engine Optimization (GEO) readiness.</p>', unsafe_allow_html=True)

# Input form
url = st.text_input(
    "Website URL",
    placeholder="https://example.com/page",
    help="📝 Enter the complete URL including protocol (https://). Example: https://example.com/blog/post-title"
)

use_custom_queries = st.checkbox(
    "Use custom queries",
    help="Test against specific questions users might ask AI search engines"
)

queries_input = ""
if use_custom_queries:
    queries_input = st.text_area(
        "Enter queries (one per line)",
        placeholder="How to optimize for AI search\nBest SEO practices for LLMs\nGenerative Engine Optimization Guide",
        help="📝 Enter one search query per line. Use natural language questions that users might ask AI search engines.\n\nExamples:\n• How to optimize for AI search\n• Best SEO practices 2025\n• Content Marketing Tips"
    )

submit_button = st.button("Analyze", type="primary", use_container_width=True)

# Process analysis
if submit_button and url:
    with st.spinner("Analyzing your webpage..."):
        try:
            # Crawl URL
            with st.status("Fetching webpage...", expanded=False) as status:
                crawl_result = crawl_url(url)
                if crawl_result.get('error'):
                    st.error(f"Error fetching URL: {crawl_result['error']}")
                    st.stop()
                html = crawl_result['html']
                status.update(label="✓ Webpage fetched", state="complete")
            
            # Extract content
            with st.status("Extracting content...", expanded=False) as status:
                content = extract_content(html)
                status.update(label="✓ Content extracted", state="complete")
            
            # Compute features
            with st.status("Computing metrics...", expanded=False) as status:
                features = compute_features(content, content['text_content'])
                status.update(label="✓ Metrics computed", state="complete")
            
            # Parse queries
            queries = []
            if use_custom_queries and queries_input:
                queries = [q.strip() for q in queries_input.split('\n') if q.strip()]
            
            # Compute score
            with st.status("Calculating GEO score...", expanded=False) as status:
                score_data = score_page(url, content, features, queries if queries else None)
                status.update(label="✓ Score calculated", state="complete")
            
            st.success("Analysis complete!")
            
            # Display results
            st.divider()
            
            # Overall Score
            st.markdown(f"### Results for: `{url}`")
            
            overall_score = score_data['geo_score']
            
            # Determine badge class
            if overall_score >= 80:
                badge_class = "badge-excellent"
                badge_text = "Excellent"
            elif overall_score >= 60:
                badge_class = "badge-good"
                badge_text = "Good"
            elif overall_score >= 40:
                badge_class = "badge-fair"
                badge_text = "Fair"
            else:
                badge_class = "badge-poor"
                badge_text = "Poor"
            
            col1, col2, col3 = st.columns([2, 1, 1])
            with col1:
                st.metric(
                    label="Overall GEO Score",
                    value=f"{overall_score:.1f}/100"
                )
            with col2:
                st.markdown(f'<span class="score-badge {badge_class}">{badge_text}</span>', unsafe_allow_html=True)
            
            # Progress bar
            st.progress(overall_score / 100)
            
            st.divider()
            
            # Score breakdown
            st.markdown("### Score Breakdown")
            
            subscores = score_data['sub_scores']
            
            col1, col2 = st.columns(2)
            
            with col1:
                # Retrievability
                ret_score = subscores['retrievability']
                ret_color = "#10B981" if ret_score >= 60 else "#F59E0B" if ret_score >= 40 else "#EF4444"
                st.markdown(f"""
                <div class="metric-card">
                    <h4>🔍 Retrievability</h4>
                    <p style="font-size: 2rem; font-weight: 700; color: {ret_color}; margin: 0.5rem 0;">
                        {ret_score:.1f}/100
                    </p>
                    <p style="color: #6B7280; font-size: 0.875rem;">35% of total score</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Citeability
                cite_score = subscores['citeability']
                cite_color = "#10B981" if cite_score >= 60 else "#F59E0B" if cite_score >= 40 else "#EF4444"
                st.markdown(f"""
                <div class="metric-card">
                    <h4>📝 Citeability</h4>
                    <p style="font-size: 2rem; font-weight: 700; color: {cite_color}; margin: 0.5rem 0;">
                        {cite_score:.1f}/100
                    </p>
                    <p style="color: #6B7280; font-size: 0.875rem;">20% of total score</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Metadata
                meta_score = subscores['metadata_quality']
                meta_color = "#10B981" if meta_score >= 60 else "#F59E0B" if meta_score >= 40 else "#EF4444"
                st.markdown(f"""
                <div class="metric-card">
                    <h4>🏷️ Metadata Quality</h4>
                    <p style="font-size: 2rem; font-weight: 700; color: {meta_color}; margin: 0.5rem 0;">
                        {meta_score:.1f}/100
                    </p>
                    <p style="color: #6B7280; font-size: 0.875rem;">10% of total score</p>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                # Content Structure
                struct_score = subscores['content_structure']
                struct_color = "#10B981" if struct_score >= 60 else "#F59E0B" if struct_score >= 40 else "#EF4444"
                st.markdown(f"""
                <div class="metric-card">
                    <h4>🏗️ Content Structure</h4>
                    <p style="font-size: 2rem; font-weight: 700; color: {struct_color}; margin: 0.5rem 0;">
                        {struct_score:.1f}/100
                    </p>
                    <p style="color: #6B7280; font-size: 0.875rem;">25% of total score</p>
                </div>
                """, unsafe_allow_html=True)
                
                # Readability
                read_score = subscores['readability']
                read_color = "#10B981" if read_score >= 60 else "#F59E0B" if read_score >= 40 else "#EF4444"
                st.markdown(f"""
                <div class="metric-card">
                    <h4>📖 Readability</h4>
                    <p style="font-size: 2rem; font-weight: 700; color: {read_color}; margin: 0.5rem 0;">
                        {read_score:.1f}/100
                    </p>
                    <p style="color: #6B7280; font-size: 0.875rem;">10% of total score</p>
                </div>
                """, unsafe_allow_html=True)
            
            st.divider()
            
            # ⭐ Feature 1: Overall GEO Score Gauge (Speedometer Chart)
            st.markdown("### Overall GEO Score Visualization")
            
            # Create compact gauge chart
            fig = go.Figure(go.Indicator(
                mode = "gauge+number+delta",
                value = overall_score,
                domain = {'x': [0, 1], 'y': [0, 1]},
                title = {'text': "GEO Health Score", 'font': {'size': 18, 'color': '#1F2937'}},
                number = {'font': {'size': 42, 'color': '#1F2937'}},
                delta = {'reference': 70, 'increasing': {'color': "#10B981"}, 'decreasing': {'color': "#EF4444"}, 'font': {'size': 16}},
                gauge = {
                    'axis': {'range': [None, 100], 'tickwidth': 1.5, 'tickcolor': "#6B7280", 'tickfont': {'size': 11}},
                    'bar': {'color': "#10B981" if overall_score >= 70 else "#F59E0B" if overall_score >= 50 else "#EF4444", 'thickness': 0.75},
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
                        'value': overall_score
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
            
            st.divider()
            
            # ⭐ Feature 2: Sub-Score Breakdown (Radar/Spider Chart)
            st.markdown("### 🕸️ Dimension Breakdown")
            
            dimensions = ['Retrievability', 'Content Structure', 'Citeability', 'Readability', 'Metadata']
            values = [
                subscores['retrievability'],
                subscores['content_structure'],
                subscores['citeability'],
                subscores['readability'],
                subscores['metadata_quality']
            ]
            
            # Determine color based on overall score
            if overall_score >= 70:
                fill_color = 'rgba(16, 185, 129, 0.3)'
                line_color = '#10B981'
            elif overall_score >= 50:
                fill_color = 'rgba(245, 158, 11, 0.3)'
                line_color = '#F59E0B'
            elif overall_score >= 40:
                fill_color = 'rgba(251, 146, 60, 0.3)'
                line_color = '#FB923C'
            else:
                fill_color = 'rgba(239, 68, 68, 0.3)'
                line_color = '#EF4444'
            
            fig_spider = go.Figure()
            
            fig_spider.add_trace(go.Scatterpolar(
                r=values,
                theta=dimensions,
                fill='toself',
                fillcolor=fill_color,
                line=dict(color=line_color, width=2),
                name=url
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
                height=400,
                margin=dict(l=60, r=60, t=40, b=40)
            )
            
            # Center the chart
            col1, col2, col3 = st.columns([1, 3, 1])
            with col2:
                st.plotly_chart(fig_spider, use_container_width=True)
            
            # Show dimension insights
            max_dim = dimensions[values.index(max(values))]
            min_dim = dimensions[values.index(min(values))]
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"💪 **Strongest Dimension:** {max_dim} ({max(values):.0f}/100)")
            with col2:
                st.markdown(f"⚠️ **Needs Focus:** {min_dim} ({min(values):.0f}/100)")
            
            st.divider()
            
            # ⭐ Feature 3: AI Retrieval Performance
            st.markdown("###  AI Retrieval Performance")
            st.caption("How likely are AI engines to find and cite your content?")
            
            retrieval_details = score_data.get('retrievability_details', {})
            
            if retrieval_details and retrieval_details.get('avg_bm25') is not None:
                # Normalize scores to 0-100
                bm25_normalized = min(retrieval_details.get('avg_bm25', 0) * 10, 100)
                semantic_normalized = ((retrieval_details.get('avg_semantic', 0) + 1) / 2) * 100
                
                # Chart: BM25 vs Semantic Comparison
                st.markdown("####  Keyword vs Meaning-Based Relevance")
                
                fig_retrieval = go.Figure()
                
                fig_retrieval.add_trace(go.Bar(
                    name='Keyword Match (BM25)',
                    y=['Your Page'],
                    x=[bm25_normalized],
                    orientation='h',
                    marker=dict(color='#3B82F6', opacity=0.8),
                    text=[f"{bm25_normalized:.0f}"],
                    textposition='outside',
                    textfont=dict(size=14, color='#1F2937')
                ))
                
                fig_retrieval.add_trace(go.Bar(
                    name='Semantic Match (AI)',
                    y=['Your Page'],
                    x=[semantic_normalized],
                    orientation='h',
                    marker=dict(color='#10B981', opacity=0.8),
                    text=[f"{semantic_normalized:.0f}"],
                    textposition='outside',
                    textfont=dict(size=14, color='#1F2937')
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
                        tickfont=dict(size=12, color='#1F2937'),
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
                    height=200,
                    margin=dict(l=20, r=80, t=40, b=60)
                )
                
                st.plotly_chart(fig_retrieval, use_container_width=True)
                
                # Interpretation
                col1, col2 = st.columns(2)
                with col1:
                    if bm25_normalized >= 70:
                        st.success(f" **Strong Keyword Match** ({bm25_normalized:.0f}/100)")
                        st.caption("Your content contains relevant keywords that traditional search engines will recognize.")
                    elif bm25_normalized >= 40:
                        st.warning(f" **Moderate Keyword Match** ({bm25_normalized:.0f}/100)")
                        st.caption("Consider adding more specific keywords from your target queries.")
                    else:
                        st.error(f" **Weak Keyword Match** ({bm25_normalized:.0f}/100)")
                        st.caption("Missing key terms. Add exact keywords that users search for.")
                
                with col2:
                    if semantic_normalized >= 70:
                        st.success(f" **Strong AI Understanding** ({semantic_normalized:.0f}/100)")
                        st.caption("AI models can clearly understand your content's meaning and context.")
                    elif semantic_normalized >= 40:
                        st.warning(f" **Moderate AI Understanding** ({semantic_normalized:.0f}/100)")
                        st.caption("Content is understandable but could be more contextually clear.")
                    else:
                        st.error(f" **Weak AI Understanding** ({semantic_normalized:.0f}/100)")
                        st.caption("AI struggles to understand relevance. Add more context and structure.")
                
                # Explanation expander
                with st.expander(" Understanding Keyword vs Semantic Matching"):
                    st.markdown("""
                    <div style="color: #1F2937;">
                    
                    ####  What is BM25 (Keyword Matching)?
                    **BM25** ranks pages based on **exact keyword matches**. It counts how many times query words appear in your content.
                    
                    **Score Range:** 0-100 (normalized from typical 0-10 range)
                    
                    **High BM25 means:** Your content contains the exact keywords people search for.
                    
                    
                    
                    #### What is Semantic Matching?
                    **Semantic similarity** measures how well your content matches the **meaning and intent** behind queries, not just exact words.
                    
                    **Score Range:** 0-100 (normalized from -1 to 1 cosine similarity)
                    
                    **High Semantic means:** AI engines understand your content's relevance even without exact keyword matches.
                    
                    
                    
                    #### What Your Scores Mean:
                    
                    **Both High (70+):** Excellent! Optimized for both traditional search AND AI engines.
                    
                    **High BM25, Low Semantic:** Keyword-stuffed. AI can't understand context. Improve content structure.
                    
                    **Low BM25, High Semantic:** Conceptually strong but missing key terms. Add specific keywords.
                    
                    **Both Low (<40):** Major optimization needed for both keywords AND clarity.
                    
                    </div>
                    """, unsafe_allow_html=True)
            
            st.divider()
            
            # ⭐ Feature 4: Feature Presence
            st.markdown("### 🔥 GEO Feature Checklist")
            st.caption("Which optimization features are present on your page?")
            
            # Create feature presence list
            features_present = {
                'Structured Data': '🟢' if features.get('has_json_ld', False) else '🔴',
                'Proper Headings': '🟢' if features.get('total_headings', 0) >= 3 else '🟡' if features.get('total_headings', 0) >= 1 else '🔴',
                'FAQ Schema': '🟢' if features.get('has_faq_schema', False) else '🔴',
                'Citations': '🟢' if features.get('citation_count', 0) > 0 else '🔴',
                'List Density': '🟢' if features.get('has_lists', False) else '🔴',
                'Q/A Patterns': '🟢' if features.get('has_qa_pattern', False) else '🔴',
                'Meta Description': '🟢' if features.get('meta_description', '') else '🔴',
                'Title Tag': '🟢' if features.get('title', '') else '🔴',
            }
            
            # Display as a simple status table
            feature_df = pd.DataFrame([
                {'Feature': k, 'Status': v}
                for k, v in features_present.items()
            ])
            
            def style_feature(val):
                if val == '🟢':
                    return 'background-color: #D1FAE5; color: #065F46; font-weight: 600; text-align: center'
                elif val == '🟡':
                    return 'background-color: #FEF3C7; color: #92400E; font-weight: 600; text-align: center'
                elif val == '🔴':
                    return 'background-color: #FEE2E2; color: #991B1B; font-weight: 600; text-align: center'
                return 'text-align: left; color: #1F2937'
            
            styled_features = feature_df.style.applymap(style_feature, subset=['Status'])
            st.dataframe(styled_features, use_container_width=True, height=350)
            
            # Legend
            col1, col2, col3 = st.columns(3)
            with col1:
                st.markdown("🟢 **Present** - Feature implemented")
            with col2:
                st.markdown("🟡 **Partial** - Needs improvement")
            with col3:
                st.markdown("🔴 **Missing** - Not found")
            
            st.markdown("")  # Add spacing
            
            # Feature descriptions below the table
            with st.expander("📖 Feature Descriptions - Click to learn what each feature means"):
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
            
            st.divider()
            
            # Detailed Metrics
            with st.expander("📈 View Detailed Metrics", expanded=False):
                st.markdown('<div style="color: #1F2937;">', unsafe_allow_html=True)
                col1, col2 = st.columns(2)
                
                with col1:
                    st.markdown("**Retrievability Details**")
                    st.metric("Average BM25 Score", f"{score_data['retrievability_details'].get('avg_bm25', 0):.3f}")
                    st.metric("Average Semantic Score", f"{score_data['retrievability_details'].get('avg_semantic', 0):.3f}")
                
                with col2:
                    st.markdown("**Content Metrics**")
                    st.metric("Word Count", f"{features.get('word_count', 0):,}")
                    st.metric("Average Sentence Length", f"{features.get('avg_sentence_length', 0):.1f} words")
                
                st.markdown("**Structure Analysis**")
                col3, col4, col5 = st.columns(3)
                with col3:
                    st.metric("Headings (H1-H3)", f"{features.get('total_headings', 0)}")
                with col4:
                    st.metric("Lists", "Yes" if features.get('has_lists', False) else "No")
                with col5:
                    st.metric("Q&A Patterns", "Yes" if features.get('has_qa_pattern', False) else "No")
                st.markdown('</div>', unsafe_allow_html=True)
            
            # Suggestions
            st.divider()
            st.markdown("### 💡 Recommendations")
            
            st.markdown('<div style="color: #1F2937;">', unsafe_allow_html=True)
            suggestions = generate_suggestions(features, subscores)
            
            if suggestions:
                # Group by priority
                high_priority = [s for s in suggestions if s.get('priority') == 'HIGH']
                medium_priority = [s for s in suggestions if s.get('priority') == 'MEDIUM']
                low_priority = [s for s in suggestions if s.get('priority') == 'LOW']
                
                if high_priority:
                    st.markdown("**🔴 High Priority**")
                    for i, sugg in enumerate(high_priority, 1):
                        st.markdown(f"{i}. **[{sugg['category']}]** {sugg['suggestion']}")
                
                if medium_priority:
                    st.markdown("**🟡 Medium Priority**")
                    for i, sugg in enumerate(medium_priority, 1):
                        st.markdown(f"{i}. **[{sugg['category']}]** {sugg['suggestion']}")
                
                if low_priority:
                    st.markdown("**🟢 Low Priority**")
                    for i, sugg in enumerate(low_priority, 1):
                        st.markdown(f"{i}. **[{sugg['category']}]** {sugg['suggestion']}")
            else:
                st.info("Your page is well-optimized! Keep monitoring for changes.")
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Action buttons
            col1, col2 = st.columns(2)
            with col1:
                if st.button("🔄 Analyze Another URL", use_container_width=True):
                    st.rerun()
            with col2:
                st.download_button(
                    label="📥 Download Report (JSON)",
                    data=str(score_data),
                    file_name=f"geo_report_{url.replace('https://', '').replace('/', '_')}.json",
                    mime="application/json",
                    use_container_width=True
                )
        
        except Exception as e:
            st.error(f"Error analyzing URL: {str(e)}")
            st.info("Please check that the URL is valid and accessible.")

elif submit_button:
    st.warning("Please enter a URL to analyze.")