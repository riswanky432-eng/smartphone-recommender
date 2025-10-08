import streamlit as st
from backend.model_utils import search_phone
import time

# Page Configuration with custom theme
st.set_page_config(
    page_title="SmartPhone Recommender | Find Your Perfect Phone",
    page_icon="",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for stunning UI
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Inter:wght@300;400;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
        background-attachment: fixed;
    }
    
    /* Animated Background Particles */
    @keyframes float {
        0% { transform: translateY(0px) translateX(0px); opacity: 0.3; }
        50% { transform: translateY(-20px) translateX(10px); opacity: 0.8; }
        100% { transform: translateY(0px) translateX(0px); opacity: 0.3; }
    }
    
    /* Main Title Styling */
    .main-header {
        font-family: 'Orbitron', sans-serif;
        font-size: 4.5rem;
        font-weight: 900;
        background: linear-gradient(45deg, #00d4ff, #ff00ff, #00ff88);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 10px;
        animation: glow 3s ease-in-out infinite;
        text-transform: uppercase;
        letter-spacing: 3px;
        position: relative;
    }
    
    @keyframes glow {
        0%, 100% { filter: brightness(1) drop-shadow(0 0 20px rgba(0, 212, 255, 0.5)); }
        50% { filter: brightness(1.2) drop-shadow(0 0 40px rgba(255, 0, 255, 0.8)); }
    }
    
    .subtitle {
        font-family: 'Inter', sans-serif;
        font-size: 1.3rem;
        color: rgba(255, 255, 255, 0.85);
        text-align: center;
        margin-bottom: 50px;
        font-weight: 300;
        letter-spacing: 1px;
    }
    
    /* Search Container */
    .search-container {
        background: rgba(255, 255, 255, 0.05);
        backdrop-filter: blur(10px);
        border-radius: 25px;
        padding: 40px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        box-shadow:
            0 8px 32px 0 rgba(31, 38, 135, 0.37),
            inset 0 0 20px rgba(255, 255, 255, 0.05);
        margin-bottom: 40px;
        position: relative;
        overflow: hidden;
    }
    
    .search-container::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(0, 212, 255, 0.1) 0%, transparent 70%);
        animation: rotate 10s linear infinite;
    }
    
    @keyframes rotate {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Input Field Styling - Changed text color to black */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.95) !important;
        border: 2px solid rgba(0, 212, 255, 0.3) !important;
        border-radius: 15px !important;
        color: #000000 !important;
        padding: 15px 20px !important;
        font-size: 1.1rem !important;
        font-family: 'Inter', sans-serif !important;
        transition: all 0.3s ease !important;
        box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.1);
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #00d4ff !important;
        box-shadow:
            0 0 20px rgba(0, 212, 255, 0.4),
            inset 0 2px 10px rgba(0, 0, 0, 0.1) !important;
        transform: translateY(-2px);
    }
    
    .stTextInput > div > div > input::placeholder {
        color: rgba(0, 0, 0, 0.6) !important;
    }
    
    /* Button Styling */
    .stButton > button {
        background: linear-gradient(45deg, #00d4ff, #ff00ff);
        color: white !important;
        border: none !important;
        padding: 12px 50px !important;
        font-size: 1.2rem !important;
        font-weight: 600 !important;
        border-radius: 50px !important;
        font-family: 'Inter', sans-serif !important;
        letter-spacing: 1px;
        transition: all 0.3s ease !important;
        box-shadow: 0 4px 20px rgba(0, 212, 255, 0.4);
        position: relative;
        overflow: hidden;
        text-transform: uppercase;
    }
    
    .stButton > button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(255, 255, 255, 0.3), transparent);
        transition: left 0.5s;
    }
    
    .stButton > button:hover::before {
        left: 100%;
    }
    
    .stButton > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 30px rgba(255, 0, 255, 0.5);
    }
    
    /* Phone Card Styling */
    .phone-card {
        background: linear-gradient(135deg, rgba(255, 255, 255, 0.1) 0%, rgba(255, 255, 255, 0.05) 100%);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 30px;
        margin-bottom: 25px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        box-shadow:
            0 8px 32px 0 rgba(31, 38, 135, 0.37),
            inset 0 0 10px rgba(255, 255, 255, 0.05);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
    }
    
    .phone-card::after {
        content: '';
        position: absolute;
        top: -2px;
        left: -2px;
        right: -2px;
        bottom: -2px;
        background: linear-gradient(45deg, #00d4ff, #ff00ff, #00ff88, #00d4ff);
        border-radius: 20px;
        z-index: -1;
        opacity: 0;
        transition: opacity 0.3s ease;
        background-size: 300% 300%;
        animation: gradientShift 3s ease infinite;
    }
    
    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }
    
    .phone-card:hover::after {
        opacity: 0.7;
    }
    
    .phone-card:hover {
        transform: translateY(-5px) scale(1.02);
        box-shadow:
            0 15px 40px 0 rgba(31, 38, 135, 0.5),
            0 0 30px rgba(0, 212, 255, 0.3);
    }
    
    .phone-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 1.8rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00d4ff, #ff00ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 20px;
        display: inline-block;
    }
    
    .spec-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 15px;
        margin: 20px 0;
    }
    
    .spec-item {
        background: rgba(255, 255, 255, 0.05);
        padding: 15px;
        border-radius: 12px;
        border: 1px solid rgba(255, 255, 255, 0.1);
        transition: all 0.3s ease;
    }
    
    .spec-item:hover {
        background: rgba(255, 255, 255, 0.08);
        transform: translateX(5px);
        border-color: rgba(0, 212, 255, 0.3);
    }
    
    .spec-label {
        font-size: 0.85rem;
        color: rgba(255, 255, 255, 0.6);
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 5px;
        font-weight: 600;
    }
    
    .spec-value {
        font-size: 1.1rem;
        color: rgba(255, 255, 255, 0.95);
        font-weight: 500;
    }
    
    .price-tag {
        background: linear-gradient(45deg, #00ff88, #00d4ff);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2rem;
        font-weight: 700;
        font-family: 'Orbitron', sans-serif;
        display: inline-block;
        margin: 20px 0;
    }
    
    .buy-buttons {
        display: flex;
        gap: 15px;
        margin-top: 20px;
    }
    
    .buy-button {
        flex: 1;
        padding: 12px 24px;
        border-radius: 10px;
        text-decoration: none;
        font-weight: 600;
        text-align: center;
        transition: all 0.3s ease;
        font-family: 'Inter', sans-serif;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        gap: 8px;
    }
    
    .amazon-button {
        background: linear-gradient(135deg, #ff9900, #ffb347);
        color: white;
        box-shadow: 0 4px 15px rgba(255, 153, 0, 0.3);
    }
    
    .amazon-button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(255, 153, 0, 0.5);
    }
    
    .flipkart-button {
        background: linear-gradient(135deg, #2874f0, #5b9aff);
        color: white;
        box-shadow: 0 4px 15px rgba(40, 116, 240, 0.3);
    }
    
    .flipkart-button:hover {
        transform: translateY(-3px);
        box-shadow: 0 8px 25px rgba(40, 116, 240, 0.5);
    }
    
    /* Loading Animation */
    .loading-spinner {
        display: inline-block;
        width: 50px;
        height: 50px;
        border: 3px solid rgba(255, 255, 255, 0.3);
        border-radius: 50%;
        border-top-color: #00d4ff;
        animation: spin 1s ease-in-out infinite;
        margin: 20px auto;
    }
    
    @keyframes spin {
        to { transform: rotate(360deg); }
    }
    
    /* Warning Message */
    .stAlert {
        background: rgba(255, 100, 100, 0.1) !important;
        border: 1px solid rgba(255, 100, 100, 0.3) !important;
        border-radius: 10px !important;
        backdrop-filter: blur(10px);
    }
    
    /* Hide Streamlit Elements */
    #MainMenu {visibility: hidden;}
    .stDeployButton {display: none;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.5rem;
        }
        .spec-grid {
            grid-template-columns: 1fr;
        }
        .buy-buttons {
            flex-direction: column;
        }
    }
</style>
""", unsafe_allow_html=True)

# Header Section
st.markdown('<h1 class="main-header"> SmartPhone Recommender</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Discover your perfect smartphone with AI-powered recommendations</p>', unsafe_allow_html=True)

# Search Section
with st.container():
    st.markdown('<div class="search-container">', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 3, 1])
    with col2:
        query = st.text_input("", placeholder="🔍 Enter phone name (e.g., iPhone 15, Samsung Galaxy S24)...", label_visibility="collapsed")
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
        with col_btn2:
            search_button = st.button(" SEARCH", use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)

# Results Section
if search_button:
    if query:
        with st.spinner(''):
            st.markdown('<div class="loading-spinner"></div>', unsafe_allow_html=True)
            time.sleep(0.5)  # Small delay for effect
            
            results = search_phone(query, top_n=5)
            
            if not results.empty:
                st.markdown("###  Top Recommendations", unsafe_allow_html=True)
                
                for idx, (_, row) in enumerate(results.iterrows(), 1):
                    # Animated entrance for cards
                    st.markdown(f"""
                    <style>
                    @keyframes slideIn{idx} {{
                        from {{
                            opacity: 0;
                            transform: translateY(30px);
                        }}
                        to {{
                            opacity: 1;
                            transform: translateY(0);
                        }}
                    }}
                    .card-{idx} {{
                        animation: slideIn{idx} 0.5s ease-out {0.1 * idx}s both;
                    }}
                    </style>
                    """, unsafe_allow_html=True)
                    
                    st.markdown(f'<div class="phone-card card-{idx}">', unsafe_allow_html=True)
                    
                    # Phone Title
                    st.markdown(f'<div class="phone-title">{row["Company Name"]} {row["Model Name"]}</div>', unsafe_allow_html=True)
                    
                    # Price
                    st.markdown(f'<div class="price-tag">₹{row["price_inr"]:,}</div>', unsafe_allow_html=True)
                    
                    # Specifications Grid
                    st.markdown(f"""
                    <div class="spec-grid">
                        <div class="spec-item">
                            <div class="spec-label">💾 RAM</div>
                            <div class="spec-value">{row['RAM']}</div>
                        </div>
                        <div class="spec-item">
                            <div class="spec-label">⚙️ Processor</div>
                            <div class="spec-value">{row['Processor']}</div>
                        </div>
                        <div class="spec-item">
                            <div class="spec-label">🔋 Battery</div>
                            <div class="spec-value">{row['Battery Capacity']}</div>
                        </div>
                        <div class="spec-item">
                            <div class="spec-label">📱 Screen</div>
                            <div class="spec-value">{row['Screen Size']}</div>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Buy Buttons
                    st.markdown(f"""
                    <div class="buy-buttons">
                        <a href="{row['amazon_search']}" target="_blank" class="buy-button amazon-button">
                            🛒 Buy on Amazon
                        </a>
                        <a href="{row['flipkart_search']}" target="_blank" class="buy-button flipkart-button">
                            🛍️ Buy on Flipkart
                        </a>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.info(" No results found. Try searching with a different phone name!")
    else:
        st.warning(" Please enter a phone name to search.")

# Footer
st.markdown("""
<div style="text-align: center; margin-top: 60px; padding: 20px; color: rgba(255,255,255,0.6);">
    <p style="font-size: 0.9rem;">Made with using AI | © 2024 SmartPhone Recommender</p>
</div>
""", unsafe_allow_html=True)