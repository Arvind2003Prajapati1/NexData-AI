import streamlit as st

# ── Helper function for feature cards
def create_feature_card(icon, title, description, color1, color2, delay):
    return f"""
    <div style="background: rgba(30, 41, 59, 0.5); backdrop-filter: blur(12px); border: 1px solid rgba(255, 255, 255, 0.06); 
                border-radius: 20px; padding: 28px; transition: all 0.4s ease; animation: fadeIn 0.6s ease-out {delay} both;
                position: relative; overflow: hidden; height: 100%;" 
         onmouseover="this.style.transform='translateY(-5px) scale(1.02)'; this.style.borderColor='{color1}4D'; this.style.boxShadow='0 20px 40px rgba(0,0,0,0.2)'" 
         onmouseout="this.style.transform='translateY(0) scale(1)'; this.style.borderColor='rgba(255, 255, 255, 0.06)'; this.style.boxShadow='none'">
        <div style="position: absolute; top: 0; left: 0; right: 0; height: 3px; background: linear-gradient(90deg, {color1}, {color2});"></div>
        <div style="font-size: 2.5rem; margin-bottom: 16px; filter: drop-shadow(0 0 12px {color1}66);">{icon}</div>
        <div style="font-weight: 700; color: #f8fafc; font-size: 1.15rem; margin-bottom: 10px;">{title}</div>
        <div style="color: #94a3b8; font-size: 0.9rem; line-height: 1.7;">{description}</div>
    </div>
    """

# ── Pre-import all view modules at startup (Python caches these, so navigation is instant)
from utils.css_styles import apply_custom_css
from views.upload import show_upload_page
from views.dashboard import show_dashboard
from views.ai_insights import show_ai_insights
from views.chat import show_chat_page

# ── Page Configuration ────────────────────────────────────────────
st.set_page_config(
    page_title="NexData | AI Analyst",
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Apply custom CSS (cached by Python — only runs the function once)
@st.cache_resource
def get_css():
    return apply_custom_css()
st.markdown(get_css(), unsafe_allow_html=True)

# ── Initialize Session State ──────────────────────────────────────
if 'data' not in st.session_state:
    st.session_state.data = None
if 'cleaned_data' not in st.session_state:
    st.session_state.cleaned_data = None
if 'filename' not in st.session_state:
    st.session_state.filename = ""

# ── Sidebar Navigation ────────────────────────────────────────────
with st.sidebar:

    # ── Logo + Branding
    st.markdown("""
    <div style="text-align: center; margin: 15px 0 35px 0;">
        <div style="font-size: 3.5rem; margin-bottom: 5px; filter: drop-shadow(0 0 10px rgba(56,189,248,0.4));">🌌</div>
        <div style="font-size: 1.8rem; font-weight: 800; letter-spacing: -0.5px;
                    color: #38bdf8; text-shadow: 0 0 15px rgba(56,189,248,0.4);">
            NexData AI
        </div>
        <div style="color: #64748b; font-size: 0.75rem; letter-spacing: 3px; text-transform: uppercase; font-weight: 600; margin-top: 8px;">
            Data Intelligence
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Live Status Badge
    from datetime import datetime
    now = datetime.now()
    time_str = now.strftime("%H:%M")
    date_str = now.strftime("%d %b %Y")
    st.markdown(f"""
    <div style="display: flex; align-items: center; justify-content: space-between; padding: 0 5px; margin-bottom: 25px;">
        <div>
            <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 4px;">
                <span style="width: 8px; height: 8px; background: #10b981; border-radius: 50%; box-shadow: 0 0 8px rgba(16, 185, 129, 0.6);"></span>
                <span style="color: #e2e8f0; font-size: 0.85rem; font-weight: 600;">System Live</span>
            </div>
            <div style="color: #64748b; font-size: 0.75rem;">{date_str}</div>
        </div>
        <div style="color: #38bdf8; font-family: monospace; font-size: 1.1rem; font-weight: 700;">{time_str}</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Navigation
    nav_icons = {
        "Home": "🏠",
        "Upload & Clean": "🧹",
        "Dashboard Visuals": "📊",
        "AI Insights": "💡",
        "Chat with Data": "🧠"
    }
    pages = list(nav_icons.keys())
    
    # Handle navigation target (set by buttons)
    if 'nav_target' in st.session_state:
        target = st.session_state.nav_target
        del st.session_state.nav_target
        if target in pages:
            st.session_state.nav_selection = target
            st.rerun()
    
    # Initialize navigation in session state
    if 'nav_selection' not in st.session_state:
        st.session_state.nav_selection = "Home"
    
    navigation = st.radio(
        "Navigation",
        pages,
        index=pages.index(st.session_state.nav_selection),
        format_func=lambda x: f"{nav_icons[x]}  {x}",
        label_visibility="collapsed"
    )
    
    # Ensure navigation is always visible
    st.markdown("---")

    st.markdown("<div style='height:12px'></div>", unsafe_allow_html=True)

    # ── Active File Info
    if st.session_state.data is not None:
        rows = len(st.session_state.data)
        cols = len(st.session_state.data.columns)
        st.markdown(f"""
        <div style="background:rgba(34,197,94,0.08); border:1px solid rgba(34,197,94,0.2);
                    border-radius:10px; padding:10px 12px; margin-bottom:10px;">
            <div style="color:#22c55e; font-size:0.78rem; font-weight:700; margin-bottom:4px;">📂 Active Dataset</div>
            <div style="color:#e2e8f0; font-size:0.82rem; word-break:break-all;">{st.session_state.filename}</div>
            <div style="margin-top:6px; display:flex; gap:10px;">
                <span style="background:rgba(56,189,248,0.1); color:#38bdf8; border-radius:6px;
                             padding:2px 8px; font-size:0.75rem;">{rows} rows</span>
                <span style="background:rgba(129,140,248,0.1); color:#818cf8; border-radius:6px;
                             padding:2px 8px; font-size:0.75rem;">{cols} cols</span>
            </div>
        </div>
        """, unsafe_allow_html=True)
        
        # Clear Data button with confirmation
        if st.button("Clear Data 🗑️", key="clear_data_sidebar"):
            st.session_state.show_clear_warning = True
        
        # Show confirmation dialog
        if st.session_state.get('show_clear_warning', False):
            st.warning("⚠️ **Are you sure you want to clear all data?** This action cannot be undone.")
            
            # Simple Yes/No buttons
            col_yes, col_no = st.columns([1, 1])
            with col_yes:
                if st.button("Yes", type="primary", key="confirm_clear", use_container_width=True):
                    for key in list(st.session_state.keys()):
                        del st.session_state[key]
                    st.session_state.show_clear_warning = False
                    st.rerun()
            with col_no:
                if st.button("No", key="cancel_clear", use_container_width=True):
                    st.session_state.show_clear_warning = False
                    st.rerun()

# ── Main Content Router ───────────────────────────────────────────
if navigation == "Home":
    st.markdown("<h1 class='gradient-text' style='text-align: center; font-size: clamp(2rem, 8vw, 4rem); margin-bottom: 0;'>NexData AI</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='text-align: center; color: #94a3b8; margin-top: 0; font-size: clamp(1rem, 3.5vw, 1.3rem);'>Next-Generation Data Analysis</h3>", unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Premium Feature Cards - Using Streamlit columns for better rendering
    row1_col1, row1_col2, row1_col3 = st.columns(3)
    
    with row1_col1:
        st.markdown(create_feature_card("🧹", "Smart Cleaning", "Auto-fix missing values, drop duplicates, and correct datatypes with AI", "#38bdf8", "#818cf8", "0s"), unsafe_allow_html=True)
    
    with row1_col2:
        st.markdown(create_feature_card("📊", "Auto Visuals", "Generate stunning interactive charts automatically", "#a855f7", "#c084fc", "0.1s"), unsafe_allow_html=True)
    
    with row1_col3:
        st.markdown(create_feature_card("🧠", "Data Chat", "Ask questions in plain English, get instant AI answers", "#6366f1", "#818cf8", "0.2s"), unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    row2_col1, row2_col2, row2_col3 = st.columns(3)
    
    with row2_col1:
        st.markdown(create_feature_card("💡", "Instant Insights", "Uncover hidden correlations and trends automatically", "#22c55e", "#4ade80", "0.3s"), unsafe_allow_html=True)
    
    with row2_col2:
        st.markdown(create_feature_card("📥", "1-Click Exports", "Download cleaned CSV and reports instantly", "#f59e0b", "#fbbf24", "0.4s"), unsafe_allow_html=True)
    
    with row2_col3:
        st.markdown(create_feature_card("🔒", "100% Local & Secure", "Your data never leaves your machine", "#ef4444", "#f87171", "0.5s"), unsafe_allow_html=True)

    st.markdown("<br><br>", unsafe_allow_html=True)
    
    # Call to Action
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Get Started - Upload Your Data", width='stretch', type="primary", key="get_started"):
            # Set navigation target and rerun
            st.session_state.nav_target = "Upload & Clean"
            st.rerun()
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<p style='text-align:center; color:#64748b; font-size:0.95rem;'>💡 Select <b>Upload & Clean</b> from the sidebar to begin</p>", unsafe_allow_html=True)

elif navigation == "Upload & Clean":
    show_upload_page()
    
elif navigation == "Dashboard Visuals":
    show_dashboard()
    
elif navigation == "AI Insights":
    show_ai_insights()
    
elif navigation == "Chat with Data":
    show_chat_page()
