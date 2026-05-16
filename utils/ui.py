import streamlit as st

def apply_custom_css():
    """Applies custom CSS for modern premium AI SaaS dashboard styling."""
    custom_css = """
    <style>
    /* Keyframes for animations */
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    @keyframes shimmer {
        0% { background-position: -1000px 0; }
        100% { background-position: 1000px 0; }
    }

    @keyframes pulse {
        0% { opacity: 1; }
        50% { opacity: 0.7; }
        100% { opacity: 1; }
    }
    
    /* Main container background with subtle gradient mesh */
    .stApp {
        background: radial-gradient(circle at 15% 50%, rgba(20, 15, 45, 1) 0%, rgba(10, 14, 23, 1) 100%);
        color: #E0E6ED;
        animation: fadeIn 0.5s ease-in-out;
    }
    
    /* Sidebar styling */
    section[data-testid="stSidebar"] {
        background-color: rgba(14, 20, 33, 0.7) !important;
        backdrop-filter: blur(15px);
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    
    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(20, 27, 45, 0.4);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border-radius: 16px;
        padding: 24px;
        border: 1px solid rgba(255, 255, 255, 0.08);
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.3);
        margin-bottom: 20px;
        transition: all 0.3s ease-in-out;
        animation: fadeIn 0.6s ease-out backwards;
    }
    .glass-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(0, 229, 255, 0.15);
        border-color: rgba(0, 229, 255, 0.3);
    }
    
    /* Gradient Text */
    .text-gradient {
        background: linear-gradient(90deg, #00E5FF, #B92B27, #1565C0);
        background: linear-gradient(90deg, #00E5FF 0%, #D000FF 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
    }
    
    /* Headers inside cards */
    .glass-card h3 {
        margin-top: 0;
        color: #A0ABBA;
        font-size: 1.1rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 15px;
    }
    
    /* Values inside cards */
    .glass-card p.metric-value {
        font-size: 2.2rem;
        font-weight: 800;
        margin: 0;
        color: #FFFFFF;
        text-shadow: 0 0 20px rgba(255,255,255,0.1);
    }
    
    /* Chips / Tags */
    .skill-chip {
        display: inline-block;
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 600;
        margin: 4px;
        background: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        color: #E0E6ED;
        transition: all 0.2s ease;
    }
    .skill-chip:hover {
        background: rgba(0, 229, 255, 0.1);
        border-color: #00E5FF;
        color: #00E5FF;
    }
    
    /* Insights Highlights */
    .insight-strength { border-left: 4px solid #00E676; padding-left: 15px; margin-bottom: 10px; }
    .insight-weakness { border-left: 4px solid #FF1744; padding-left: 15px; margin-bottom: 10px; }
    .insight-suggestion { border-left: 4px solid #FFC400; padding-left: 15px; margin-bottom: 10px; }
    
    /* Progress bar styling (animated) */
    .stProgress > div > div > div > div {
        background: linear-gradient(90deg, #00E5FF 0%, #D000FF 100%);
        border-radius: 10px;
        transition: width 1s ease-in-out;
    }
    
    /* File uploader styling */
    section[data-testid="stFileUploadDropzone"] {
        background-color: rgba(20, 27, 45, 0.4);
        border: 2px dashed rgba(0, 229, 255, 0.5);
        border-radius: 15px;
        padding: 30px;
        backdrop-filter: blur(5px);
    }
    section[data-testid="stFileUploadDropzone"]:hover {
        background-color: rgba(0, 229, 255, 0.05);
        border-color: #00E5FF;
    }
    
    /* Customize primary buttons */
    button[kind="primary"] {
        background: linear-gradient(90deg, #00E5FF 0%, #0072FF 100%);
        color: #FFFFFF !important;
        font-weight: bold;
        border: none;
        border-radius: 8px;
        padding: 12px 28px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(0, 114, 255, 0.4);
    }
    button[kind="primary"]:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 229, 255, 0.6);
        background: linear-gradient(90deg, #00B3CC 0%, #0056CC 100%);
    }
    
    /* Secondary buttons */
    button[kind="secondary"] {
        background: rgba(255, 255, 255, 0.05);
        color: #E0E6ED !important;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 8px;
        transition: all 0.3s ease;
    }
    button[kind="secondary"]:hover {
        background: rgba(255, 255, 255, 0.1);
        border-color: rgba(255, 255, 255, 0.2);
    }
    
    /* Skeleton Loader */
    .skeleton-loader {
        animation: shimmer 2s infinite linear;
        background: linear-gradient(to right, rgba(20, 27, 45, 0.4) 4%, rgba(30, 40, 60, 0.6) 25%, rgba(20, 27, 45, 0.4) 36%);
        background-size: 1000px 100%;
        height: 120px;
        border-radius: 16px;
        margin-bottom: 20px;
        border: 1px solid rgba(255,255,255,0.05);
    }
    
    .skeleton-text {
        height: 20px;
        margin-bottom: 10px;
        border-radius: 4px;
        background: rgba(255, 255, 255, 0.05);
        animation: pulse 1.5s infinite ease-in-out;
    }
    </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)

def render_metric_card(title: str, value: str, icon: str = ""):
    """Renders a styled metric glass-card."""
    card_html = f"""
    <div class="glass-card">
        <h3>{icon} {title}</h3>
        <p class="metric-value">{value}</p>
    </div>
    """
    st.markdown(card_html, unsafe_allow_html=True)

def render_glass_card(content: str):
    """Renders raw HTML inside a glass-card."""
    st.markdown(f'<div class="glass-card">{content}</div>', unsafe_allow_html=True)

def render_skeleton_loader():
    """Renders a skeleton loading animation."""
    skeleton_html = """
    <div class="skeleton-loader"></div>
    <div class="skeleton-text" style="width: 80%;"></div>
    <div class="skeleton-text" style="width: 60%;"></div>
    <div class="skeleton-text" style="width: 90%;"></div>
    """
    st.markdown(skeleton_html, unsafe_allow_html=True)

