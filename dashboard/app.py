import streamlit as st

# Page configuration
st.set_page_config(
    page_title="GEO Auditor - Optimize for AI Search",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://github.com/msiroya21/geo-auditor',
        'Report a bug': 'https://github.com/msiroya21/geo-auditor/issues',
        'About': 'GEO Auditor - Optimize for AI Search'
    }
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
    
    /* Main headers */
    .main-header {
        font-size: 3.5rem;
        font-weight: 700;
        color: #1F2937;
        margin-bottom: 1rem;
        text-align: center;
    }
    .sub-header {
        font-size: 1.5rem;
        color: #4B5563;
        margin-bottom: 2rem;
        text-align: center;
        line-height: 1.6;
    }
    
    /* Feature cards */
    .feature-card {
        background: white;
        padding: 2rem;
        border-radius: 0.75rem;
        border: 1px solid #E5E7EB;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        height: 100%;
        transition: transform 0.2s, box-shadow 0.2s;
    }
    .feature-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.12);
    }
    
    /* Score ranges */
    .score-range {
        background: white;
        padding: 1.25rem;
        border-radius: 0.75rem;
        border-left: 5px solid;
        margin-bottom: 1rem;
        box-shadow: 0 2px 6px rgba(0,0,0,0.06);
    }
    .score-excellent { border-left-color: #10B981; }
    .score-good { border-left-color: #F59E0B; }
    .score-fair { border-left-color: #F97316; }
    .score-poor { border-left-color: #EF4444; }
    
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
    
    /* Dimension cards */
    .dimension-card {
        background: white;
        padding: 1.5rem;
        border-radius: 0.75rem;
        border: 1px solid #E5E7EB;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    
    /* Force all headings and text to be dark */
    h1, h2, h3, h4, h5, h6 {
        color: #1F2937 !important;
    }
    .stMarkdown p, .stMarkdown li, .stMarkdown span {
        color: #374151 !important;
    }
    .stMarkdown strong {
        color: #1F2937 !important;
    }
    
    /* Expander styling */
    .streamlit-expanderHeader {
        color: #1F2937 !important;
        background: white !important;
        font-weight: 600 !important;
    }
    div[data-testid="stExpander"] {
        background: white;
        border: 1px solid #E5E7EB;
        border-radius: 0.5rem;
    }
    div[data-testid="stExpander"] p, div[data-testid="stExpander"] li {
        color: #374151 !important;
    }
    
    /* Hide header bar */
    header[data-testid="stHeader"] {
        display: none;
    }
    
    /* Hide Streamlit's auto page navigation */
    section[data-testid="stSidebarNav"] {
        display: none;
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
    
    st.markdown("### Quick Start")
    st.markdown("""
    1. Enter your webpage URL
    2. Add custom queries (optional)
    3. Get your GEO score
    4. Review suggestions
    """)
    
    st.divider()
    
    st.markdown("### Resources")
    st.markdown("[GitHub Repository](https://github.com/msiroya21/geo-auditor)")
    st.markdown("[Documentation](https://github.com/msiroya21/geo-auditor#readme)")
    
    st.divider()
    st.caption("Version 0.1.0 • November 2025")

# Main content
# Hero Section
st.markdown('<h1 class="main-header">🎯 GEO Auditor</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Optimize Your Content for AI-Powered Search Engines</p>', unsafe_allow_html=True)

st.markdown("""
<div style="text-align: center; color: #4B5563; font-size: 1.1rem; line-height: 1.8; margin-bottom: 2rem; max-width: 800px; margin-left: auto; margin-right: auto;">
Measure how well your web pages perform in AI search engines like ChatGPT, 
Perplexity, and Google SGE. Get actionable insights to improve your content's 
visibility and relevance.
</div>
""", unsafe_allow_html=True)

# CTA Buttons
col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
with col_btn1:
    pass
with col_btn2:
    if st.button("🚀 Get Your GEO Score", type="primary", use_container_width=True, key="hero_cta"):
        st.switch_page("pages/1_Analyze.py")
with col_btn3:
    pass

st.divider()

# Why GEO Matters Section
st.markdown('<h2 style="color: #1F2937; margin-bottom: 2rem;">Why Generative Engine Optimization?</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">🤖</div>
        <h3 style="color: #1F2937; text-align: center; margin-bottom: 1rem;">AI Search is Different</h3>
        <p style="color: #6B7280; line-height: 1.6;">AI engines like ChatGPT don't just index pages—they understand, synthesize, 
        and generate answers. Your content needs to be structured for machine comprehension.</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">📊</div>
        <h3 style="color: #1F2937; text-align: center; margin-bottom: 1rem;">Structure Matters More</h3>
        <p style="color: #6B7280; line-height: 1.6;">Clear headings, structured data, citations, and Q&A patterns help AI systems 
        extract and cite your content accurately in generated responses.</p>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="feature-card">
        <div style="font-size: 3rem; text-align: center; margin-bottom: 1rem;">🎯</div>
        <h3 style="color: #1F2937; text-align: center; margin-bottom: 1rem;">Measure What Matters</h3>
        <p style="color: #6B7280; line-height: 1.6;">GEO Auditor scores your content across 5 key dimensions that determine 
        how well AI can retrieve, understand, and cite your information.</p>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# How It Works Section
st.markdown('<h2 style="color: #1F2937; margin-bottom: 2rem;">How It Works</h2>', unsafe_allow_html=True)

col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("""
    <div style="color: #1F2937;">
    <h3 style="color: #374151; margin-bottom: 1.5rem;">Simple 4-Step Process</h3>
    
    <p style="color: #1F2937; line-height: 2; margin-bottom: 1rem;"><strong>1. Enter URL</strong> - Provide the webpage you want to analyze</p>
    <p style="color: #1F2937; line-height: 2; margin-bottom: 1rem;"><strong>2. Crawl & Extract</strong> - Our system fetches and parses your content</p>
    <p style="color: #1F2937; line-height: 2; margin-bottom: 1rem;"><strong>3. Analyze</strong> - We evaluate your page using BM25 and semantic similarity models</p>
    <p style="color: #1F2937; line-height: 2; margin-bottom: 1rem;"><strong>4. Get Insights</strong> - Receive a detailed score breakdown and actionable suggestions</p>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.info("""
    **Custom Queries**
    
    Test how your page performs for specific questions users might ask AI search engines.
    
    Example: "how to optimize for AI search"
    """)

st.divider()

# Scoring Dimensions Section
st.markdown('<h2 style="color: #1F2937; margin-bottom: 1rem;">The 5 Scoring Dimensions</h2>', unsafe_allow_html=True)
st.markdown('<p style="color: #6B7280; font-size: 1.1rem; margin-bottom: 2rem;">Each dimension contributes to your overall GEO score based on its importance:</p>', unsafe_allow_html=True)

# Retrievability
with st.expander("🔍 Retrievability (35% of total score)", expanded=True):
    st.markdown("""
    **How easily can AI find relevant content on your page?**
    
    This is the most critical dimension, measuring whether AI search engines can locate and extract 
    the right information from your content.
    
    **What we measure:**
    - **BM25 Score (60%)**: Keyword matching between search queries and your content
    - **Semantic Similarity (40%)**: How well your content's meaning aligns with query intent (using MiniLM embeddings)
    
    **How to improve:**
    - Use exact keywords from target queries in headings and first paragraph
    - Create content that directly answers common user questions
    - Maintain topical relevance throughout the page
    """)

# Content Structure
with st.expander("🏗️ Content Structure (25% of total score)"):
    st.markdown("""
    **Is your content organized for machine comprehension?**
    
    AI systems rely on structured markup to understand your content hierarchy and extract specific information.
    
    **What we measure:**
    - Proper heading hierarchy (H1, H2, H3)
    - Structured data (JSON-LD, Schema.org markup)
    - Q&A patterns (questions followed by clear answers)
    - Lists and bullet points (easier for AI to parse)
    
    **How to improve:**
    - Use one H1 tag and logical H2/H3 structure
    - Add FAQ sections with clear question-answer pairs
    - Implement Schema.org markup (Article, FAQPage, HowTo)
    - Break content into scannable sections with descriptive headings
    """)

# Citeability
with st.expander("📝 Citeability (20% of total score)"):
    st.markdown("""
    **How quotable and citation-friendly is your content?**
    
    AI engines prefer content with clear, standalone statements that can be cited without additional context.
    
    **What we measure:**
    - Presence of short, declarative statements
    - Citation-friendly formatting
    - Quotable facts and statistics
    
    **How to improve:**
    - Write concise sentences (15-25 words ideal for citations)
    - Include standalone facts that don't require surrounding context
    - Use blockquotes for key takeaways
    - Add data, statistics, and verifiable claims
    """)

# Readability
with st.expander("📖 Readability (10% of total score)"):
    st.markdown("""
    **Is your content clear and easy to understand?**
    
    Simpler language helps both AI systems and human readers comprehend your content accurately.
    
    **What we measure:**
    - Average sentence length
    - Word complexity
    - Paragraph structure
    
    **How to improve:**
    - Keep sentences under 25 words when possible
    - Avoid jargon unless necessary (define technical terms)
    - Use active voice
    - Break long paragraphs into smaller chunks
    """)

# Metadata Quality
with st.expander("🏷️ Metadata Quality (10% of total score)"):
    st.markdown("""
    **Are your meta tags optimized?**
    
    While less critical than content itself, metadata helps AI systems understand page context and purpose.
    
    **What we measure:**
    - Title tag quality and length
    - Meta description presence and relevance
    - Open Graph tags
    
    **How to improve:**
    - Write descriptive titles (50-60 characters)
    - Create compelling meta descriptions (150-160 characters)
    - Include target keywords naturally in metadata
    - Add Open Graph tags for social sharing
    """)

st.divider()

# Score Interpretation Guide
st.markdown('<h2 style="color: #1F2937; margin-bottom: 2rem;">Understanding Your Score</h2>', unsafe_allow_html=True)

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("""
    <div class="score-range score-excellent">
        <strong style="color: #065F46;">80-100: Excellent</strong><br>
        <span style="color: #047857;">Your content is AI-search ready with strong optimization across all dimensions.</span>
    </div>
    
    <div class="score-range score-good">
        <strong style="color: #92400E;">60-79: Good</strong><br>
        <span style="color: #B45309;">Strong foundation with minor improvements needed in specific areas.</span>
    </div>
    
    <div class="score-range score-fair">
        <strong style="color: #9A3412;">40-59: Fair</strong><br>
        <span style="color: #C2410C;">Needs improvement in multiple dimensions to be competitive in AI search.</span>
    </div>
    
    <div class="score-range score-poor">
        <strong style="color: #991B1B;">0-39: Poor</strong><br>
        <span style="color: #B91C1C;">Significant optimization required across most scoring dimensions.</span>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.info("""
    **What affects your score?**
    
    Your overall GEO score is a weighted average of all five dimensions:
    
    - Retrievability contributes the most (35%)
    - Content Structure is second (25%)
    - Citeability adds 20%
    - Readability and Metadata each add 10%
    
    Focus on improving your weakest dimensions first for the biggest score gains.
    """)

st.divider()

# Use Cases Section
st.markdown('<h2 style="color: #1F2937; margin-bottom: 2rem;">Who Should Use GEO Auditor?</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div style="color: #1F2937;">
    <h4 style="color: #374151; margin-bottom: 1rem;"> Content Creators</h4>
    <ul style="color: #6B7280; line-height: 1.8;">
    <li>Optimize blog posts for AI discovery</li>
    <li>Improve article structure</li>
    <li>Increase citation potential</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div style="color: #1F2937;">
    <h4 style="color: #374151; margin-bottom: 1rem;">🔍 SEO Professionals</h4>
    <ul style="color: #6B7280; line-height: 1.8;">
    <li>Audit client websites for AI readiness</li>
    <li>Benchmark against competitors</li>
    <li>Track optimization progress</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div style="color: #1F2937;">
    <h4 style="color: #374151; margin-bottom: 1rem;">📦 Product Teams</h4>
    <ul style="color: #6B7280; line-height: 1.8;">
    <li>Optimize documentation pages</li>
    <li>Improve help center content</li>
    <li>Enhance product descriptions</li>
    </ul>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# Final CTA
st.markdown('<h2 style="color: #1F2937; text-align: center; margin-bottom: 1.5rem;">Ready to Optimize Your Content?</h2>', unsafe_allow_html=True)

col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown("""
    <div style="text-align: center; padding: 2rem; background-color: #F9FAFB; border-radius: 0.5rem;">
        <p style="font-size: 1.2rem; margin-bottom: 1rem; color: #1F2937;">
            Analyze your first webpage and get actionable insights in seconds.
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    if st.button("🚀 Analyze Your Website", type="primary", use_container_width=True, key="footer_cta"):
        st.switch_page("pages/1_Analyze.py")
    
    st.markdown("""
    <div style="text-align: center; margin-top: 1rem;">
        <small style="color: #6B7280;">Open source • Free to use • No registration required</small>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# Footer
st.markdown("""
<div style="text-align: center; padding: 2rem 0;">
    <p style="color: #1F2937; font-weight: 600; margin-bottom: 0.5rem;">GEO Auditor - Version 0.1.0</p>
    <p style="color: #6B7280; margin-bottom: 0.5rem;">Built with Python, Streamlit, and open-source NLP tools</p>
    <p style="color: #6B7280;">
        <a href="https://github.com/msiroya21/geo-auditor" style="color: #10B981; text-decoration: none; font-weight: 600;">GitHub</a> • 
        <a href="https://github.com/msiroya21/geo-auditor#readme" style="color: #10B981; text-decoration: none; font-weight: 600;">Documentation</a>
    </p>
</div>
""", unsafe_allow_html=True)