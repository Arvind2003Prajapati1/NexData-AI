def apply_custom_css():
    css = """
    <style>
        /* Import premium fonts */
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
        
        /* ============================================
           PREMIUM DARK GRADIENT BACKGROUND
           ============================================ */
        html, body, [class*="css"], .stApp {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
            background: linear-gradient(135deg, #020617 0%, #0f172a 50%, #1e293b 100%) !important;
            background-attachment: fixed !important;
            color: #f8fafc;
        }
        
        /* Main container - reduced top padding */
        .main .block-container {
            max-width: 1200px;
            padding: 0.5rem 3rem 2rem 3rem;
            width: 100%;
            box-sizing: border-box;
        }
        
        /* Remove extra space from main content area */
        .main {
            padding-top: 0 !important;
        }
        
        /* ============================================
           PREMIUM GLASSMORPHISM CARDS
           Apple + Notion + Linear Style
           ============================================ */
        .glass-card {
            background: rgba(30, 41, 59, 0.6);
            backdrop-filter: blur(20px);
            -webkit-backdrop-filter: blur(20px);
            border-radius: 20px;
            border: 1px solid rgba(255, 255, 255, 0.08);
            box-shadow: 
                0 4px 6px -1px rgba(0, 0, 0, 0.1),
                0 2px 4px -1px rgba(0, 0, 0, 0.06),
                0 0 0 1px rgba(255, 255, 255, 0.02) inset,
                0 20px 25px -5px rgba(0, 0, 0, 0.1);
            padding: 28px;
            margin-bottom: 24px;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            position: relative;
            overflow: hidden;
            animation: fadeIn 0.6s ease-out;
        }
        
        /* Neon glow border effect */
        .glass-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; bottom: 0;
            border-radius: 20px;
            padding: 1px;
            background: linear-gradient(135deg, 
                rgba(56, 189, 248, 0.3) 0%, 
                rgba(99, 102, 241, 0.2) 50%,
                rgba(168, 85, 247, 0.1) 100%);
            -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
            -webkit-mask-composite: xor;
            mask-composite: exclude;
            pointer-events: none;
        }
        
        /* Top shine line */
        .glass-card::after {
            content: '';
            position: absolute;
            top: 0; left: 10%; right: 10%; height: 1px;
            background: linear-gradient(90deg, 
                transparent 0%, 
                rgba(255,255,255,0.2) 50%, 
                transparent 100%);
        }
        
        .glass-card:hover {
            transform: scale(1.02) translateY(-2px);
            box-shadow: 
                0 20px 25px -5px rgba(0, 0, 0, 0.2),
                0 10px 10px -5px rgba(0, 0, 0, 0.1),
                0 0 0 1px rgba(255, 255, 255, 0.05) inset,
                0 0 30px rgba(56, 189, 248, 0.1);
            border-color: rgba(56, 189, 248, 0.2);
        }
        
        /* ============================================
           PREMIUM KPI CARDS
           ============================================ */
        .kpi-card {
            background: rgba(30, 41, 59, 0.5);
            backdrop-filter: blur(12px);
            border: 1px solid rgba(255, 255, 255, 0.06);
            border-radius: 16px;
            padding: 24px;
            text-align: center;
            transition: all 0.3s ease;
            position: relative;
            overflow: hidden;
            animation: fadeIn 0.5s ease-out;
        }
        
        .kpi-card::before {
            content: '';
            position: absolute;
            top: 0; left: 0; right: 0; height: 2px;
            background: linear-gradient(90deg, #38bdf8, #818cf8, #c084fc);
            opacity: 0.6;
        }
        
        .kpi-card:hover {
            transform: translateY(-3px);
            border-color: rgba(56, 189, 248, 0.3);
            box-shadow: 0 10px 40px rgba(56, 189, 248, 0.15);
        }
        
        .kpi-value {
            font-size: 2.4rem;
            font-weight: 700;
            background: linear-gradient(135deg, #38bdf8 0%, #818cf8 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 8px;
            letter-spacing: -0.02em;
        }
        
        /* ============================================
           ANIMATIONS
           ============================================ */
        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        @keyframes slideIn {
            from { opacity: 0; transform: translateX(-20px); }
            to { opacity: 1; transform: translateX(0); }
        }
        
        @keyframes pulse {
            0%, 100% { transform: scale(1); }
            50% { transform: scale(1.05); }
        }
        
        @keyframes glow {
            0%, 100% { box-shadow: 0 0 5px rgba(56, 189, 248, 0.5); }
            50% { box-shadow: 0 0 20px rgba(56, 189, 248, 0.8), 0 0 40px rgba(56, 189, 248, 0.4); }
        }
        
        /* Apply fadeIn to main sections */
        .element-container {
            animation: fadeIn 0.6s ease-out;
        }
        
        /* ============================================
           PREMIUM SIDEBAR
           ============================================ */
        [data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%) !important;
            border-right: 1px solid rgba(255, 255, 255, 0.05);
        }
        
        [data-testid="stSidebarNav"] {
            display: none;
        }
        
        /* ============================================
           PREMIUM BUTTONS
           ============================================ */
        .stButton>button {
            background: linear-gradient(135deg, #3b82f6 0%, #6366f1 100%);
            color: white !important;
            border: none;
            border-radius: 12px;
            padding: 12px 28px;
            font-weight: 600;
            font-size: 0.95rem;
            width: 100%;
            transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
            box-shadow: 
                0 4px 6px -1px rgba(59, 130, 246, 0.2),
                0 2px 4px -1px rgba(59, 130, 246, 0.1),
                0 0 0 1px rgba(255, 255, 255, 0.1) inset;
            position: relative;
            overflow: hidden;
        }
        
        .stButton>button::before {
            content: '';
            position: absolute;
            top: 0; left: -100%; width: 100%; height: 100%;
            background: linear-gradient(90deg, transparent, rgba(255,255,255,0.2), transparent);
            transition: left 0.5s;
        }
        
        .stButton>button:hover::before {
            left: 100%;
        }
        
        .stButton>button:hover {
            box-shadow: 
                0 10px 15px -3px rgba(99, 102, 241, 0.3),
                0 4px 6px -2px rgba(99, 102, 241, 0.1),
                0 0 0 1px rgba(255, 255, 255, 0.15) inset;
            transform: translateY(-2px);
        }
        
        .stButton>button:active {
            transform: translateY(0);
        }
        
        .stButton>button:disabled {
            opacity: 0.5;
            cursor: not-allowed;
            transform: none;
        }

        /* ============================================
           PREMIUM DATA TABLE
           ============================================ */
        .dataframe-container {
            width: 100%;
            overflow-x: auto;
            border-radius: 16px;
            background: rgba(15, 23, 42, 0.6);
            border: 1px solid rgba(255, 255, 255, 0.06);
            padding: 16px;
            backdrop-filter: blur(10px);
        }

        [data-testid="stDataFrame"] {
            width: 100% !important;
            font-family: 'Inter', sans-serif !important;
        }

        .block-container {
            overflow-x: hidden !important;
        }

        /* Premium Table Styling */
        [data-testid="stDataFrame"] td {
            max-width: 200px !important;
            min-width: 100px !important;
            white-space: nowrap !important;
            overflow: hidden !important;
            text-overflow: ellipsis !important;
            font-size: 0.9rem !important;
            padding: 12px 16px !important;
            border-bottom: 1px solid rgba(255, 255, 255, 0.04) !important;
            color: #e2e8f0 !important;
            transition: background 0.2s ease;
        }
        
        [data-testid="stDataFrame"] th {
            max-width: 200px !important;
            min-width: 100px !important;
            white-space: nowrap !important;
            overflow: hidden !important;
            text-overflow: ellipsis !important;
            font-size: 0.85rem !important;
            font-weight: 600 !important;
            padding: 14px 16px !important;
            background: rgba(30, 41, 59, 0.95) !important;
            border-bottom: 2px solid rgba(56, 189, 248, 0.3) !important;
            color: #38bdf8 !important;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            position: sticky !important;
            top: 0 !important;
            z-index: 10 !important;
        }
        
        /* Row hover */
        [data-testid="stDataFrame"] tr:hover td {
            background: rgba(56, 189, 248, 0.08) !important;
        }
        
        /* Alternating rows */
        [data-testid="stDataFrame"] tr:nth-child(even) td {
            background: rgba(30, 41, 59, 0.3) !important;
        }
        
        /* Index column */
        [data-testid="stDataFrame"] th:first-child,
        [data-testid="stDataFrame"] td:first-child {
            max-width: 70px !important;
            min-width: 60px !important;
            text-align: center !important;
            background: rgba(30, 41, 59, 0.8) !important;
            color: #94a3b8 !important;
            font-weight: 500 !important;
        }

        /* Mobile responsiveness */
        @media screen and (max-width: 768px) {
            .glass-card {
                padding: 16px !important;
                margin-bottom: 16px !important;
            }
            .kpi-value {
                font-size: 1.6rem !important;
            }
            [data-testid="stDataFrame"] {
                font-size: 0.85rem !important;
            }
        }

        /* Headers */
        h1, h2, h3, h4 {
            background: -webkit-linear-gradient(45deg, #f8fafc, #94a3b8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 700 !important;
            letter-spacing: -0.5px;
        }
        
        .gradient-text {
            background: -webkit-linear-gradient(45deg, #38bdf8, #818cf8, #c084fc);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-weight: 800;
        }
        
        /* ============================================
           PREMIUM DRAG & DROP UPLOAD
           ============================================ */
        [data-testid="stFileUploadDropzone"] {
            background: rgba(30, 41, 59, 0.4) !important;
            border: 2px dashed rgba(56, 189, 248, 0.3) !important;
            border-radius: 20px !important;
            transition: all 0.4s cubic-bezier(0.4, 0, 0.2, 1);
            padding: 60px 40px !important;
            min-height: 200px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
        }
        
        [data-testid="stFileUploadDropzone"]:hover {
            border-color: #38bdf8 !important;
            border-style: solid !important;
            background: rgba(56, 189, 248, 0.08) !important;
            box-shadow: 
                0 0 0 4px rgba(56, 189, 248, 0.1),
                0 20px 25px -5px rgba(0, 0, 0, 0.1);
            transform: scale(1.01);
        }
        
        [data-testid="stFileUploadDropzone"] > div {
            color: #94a3b8 !important;
            font-size: 1.1rem !important;
        }
        
        /* Upload icon styling */
        [data-testid="stFileUploadDropzone"] svg {
            width: 48px !important;
            height: 48px !important;
            color: #38bdf8 !important;
            margin-bottom: 16px;
        }
        
        /* Expanders */
        .streamlit-expanderHeader {
            background-color: rgba(30, 41, 59, 0.6) !important;
            border-radius: 8px !important;
            backdrop-filter: blur(5px);
            border: 1px solid rgba(255,255,255,0.05);
            font-weight: 600 !important;
        }
        
        /* ============================================
           PREMIUM INPUT FIELDS
           ============================================ */
        .stTextInput>div>div>input,
        .stNumberInput input,
        .stDateInput input {
            background: rgba(15, 23, 42, 0.6) !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            border-radius: 12px !important;
            color: #f8fafc !important;
            padding: 12px 16px !important;
            font-size: 0.95rem !important;
            transition: all 0.3s ease;
        }
        
        .stTextInput>div>div>input:focus,
        .stNumberInput input:focus,
        .stDateInput input:focus {
            border-color: #38bdf8 !important;
            box-shadow: 0 0 0 3px rgba(56, 189, 248, 0.1) !important;
            background: rgba(15, 23, 42, 0.8) !important;
        }
        
        /* Placeholder styling */
        .stTextInput input::placeholder {
            color: #64748b !important;
        }
        
        /* ============================================
           EMPTY STATE UX
           ============================================ */
        .empty-state {
            text-align: center;
            padding: 80px 40px;
            background: rgba(30, 41, 59, 0.4);
            border-radius: 24px;
            border: 2px dashed rgba(255, 255, 255, 0.1);
        }
        
        .empty-state-icon {
            font-size: 4rem;
            margin-bottom: 24px;
            opacity: 0.8;
        }
        
        .empty-state-title {
            font-size: 1.5rem;
            font-weight: 600;
            color: #f8fafc;
            margin-bottom: 12px;
        }
        
        .empty-state-subtitle {
            font-size: 1rem;
            color: #94a3b8;
            max-width: 400px;
            margin: 0 auto;
        }

        /* Selectboxes */
        .stSelectbox>div>div {
            background-color: rgba(15, 23, 42, 0.6) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 8px !important;
        }
        
        /* Plotly Backgrounds */
        .js-plotly-plot .plotly .bg {
            fill: transparent !important;
        }
        
        /* Tabs */
        .stTabs [data-baseweb="tab-list"] {
            gap: 24px;
            background-color: rgba(30, 41, 59, 0.4);
            border-radius: 12px;
            padding: 10px;
            border: 1px solid rgba(255,255,255,0.05);
        }
        
        .stTabs [data-baseweb="tab"] {
            height: 40px;
            white-space: pre-wrap;
            background-color: transparent !important;
            border-radius: 8px;
            color: #94a3b8;
            transition: all 0.3s ease;
        }
        
        .stTabs [aria-selected="true"] {
            background-color: rgba(56, 189, 248, 0.1) !important;
            color: #38bdf8 !important;
            font-weight: 600;
        }

        /* ============================================
           RESPONSIVE LAYOUT IMPROVEMENTS
           ============================================ */
        @media screen and (max-width: 1024px) {
            .main .block-container {
                max-width: 100%;
                padding: 0.5rem 1.5rem 1.5rem 1.5rem !important;
            }

            h1 {
                font-size: clamp(1.8rem, 5vw, 2.8rem) !important;
            }

            h2 {
                font-size: clamp(1.4rem, 4vw, 2.1rem) !important;
            }

            h3 {
                font-size: clamp(1.2rem, 3.5vw, 1.6rem) !important;
            }
        }

        @media screen and (max-width: 768px) {
            .main .block-container {
                padding: 0.5rem 0.9rem 1.2rem 0.9rem !important;
            }

            .glass-card {
                border-radius: 14px;
                padding: 14px !important;
                margin-bottom: 14px !important;
            }

            .kpi-card {
                padding: 16px !important;
            }

            .kpi-value {
                font-size: 1.4rem !important;
            }

            .stTabs [data-baseweb="tab-list"] {
                gap: 8px;
                padding: 6px;
                overflow-x: auto;
            }

            .stTabs [data-baseweb="tab"] {
                min-width: max-content;
                height: 36px;
                font-size: 0.85rem;
            }

            [data-testid="stFileUploadDropzone"] {
                padding: 24px 14px !important;
                min-height: 150px;
            }

            [data-testid="stFileUploadDropzone"] > div {
                font-size: 0.9rem !important;
                text-align: center;
            }

            [data-testid="stFileUploadDropzone"] svg {
                width: 38px !important;
                height: 38px !important;
                margin-bottom: 10px;
            }

            .empty-state {
                padding: 36px 16px;
                border-radius: 16px;
            }
        }

        @media screen and (max-width: 480px) {
            .main .block-container {
                padding-left: 0.7rem !important;
                padding-right: 0.7rem !important;
            }

            .stButton > button {
                padding: 10px 14px;
                font-size: 0.9rem;
            }

            [data-testid="stDataFrame"] td,
            [data-testid="stDataFrame"] th {
                min-width: 80px !important;
                max-width: 150px !important;
                padding: 10px 10px !important;
                font-size: 0.78rem !important;
            }
        }
        
        /* ============================================
           PREMIUM TOOLTIPS
           ============================================ */
        [data-testid="stTooltipIcon"] {
            color: #38bdf8 !important;
        }
        
        /* ============================================
           LOADING SPINNER
           ============================================ */
        .stSpinner > div {
            border-color: #38bdf8 !important;
            border-top-color: transparent !important;
        }
        
        /* ============================================
           ALERTS & NOTIFICATIONS
           ============================================ */
        .stAlert {
            background: rgba(30, 41, 59, 0.8) !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 12px !important;
            backdrop-filter: blur(10px);
        }
        
        .stSuccess {
            background: rgba(34, 197, 94, 0.1) !important;
            border: 1px solid rgba(34, 197, 94, 0.3) !important;
            border-radius: 12px !important;
        }
        
        .stInfo {
            background: rgba(56, 189, 248, 0.1) !important;
            border: 1px solid rgba(56, 189, 248, 0.3) !important;
            border-radius: 12px !important;
        }
        
        .stWarning {
            background: rgba(245, 158, 11, 0.1) !important;
            border: 1px solid rgba(245, 158, 11, 0.3) !important;
            border-radius: 12px !important;
        }
        
        .stError {
            background: rgba(239, 68, 68, 0.1) !important;
            border: 1px solid rgba(239, 68, 68, 0.3) !important;
            border-radius: 12px !important;
        }
        
        /* ============================================
           SLIDER STYLING
           ============================================ */
        .stSlider [data-testid="stThumbValue"] {
            background: #38bdf8 !important;
            color: white !important;
            font-weight: 600 !important;
        }
        
        /* ============================================
           SCROLLBAR STYLING
           ============================================ */
        ::-webkit-scrollbar {
            width: 8px;
            height: 8px;
        }
        
        ::-webkit-scrollbar-track {
            background: rgba(15, 23, 42, 0.5);
            border-radius: 4px;
        }
        
        ::-webkit-scrollbar-thumb {
            background: rgba(56, 189, 248, 0.3);
            border-radius: 4px;
        }
        
        ::-webkit-scrollbar-thumb:hover {
            background: rgba(56, 189, 248, 0.5);
        }
    </style>
    """
    return css

def create_kpi_card(title, value, trend=None, trend_value=None):
    trend_html = ""
    if trend:
        arrow = "↑" if trend == "up" else "↓"
        color = "#22c55e" if trend == "up" else "#ef4444"
        trend_html = f'<div style="font-size: 0.75rem; color: {color}; margin-top: 4px;">{arrow} {trend_value}</div>'
    
    return f"""
    <div class="kpi-card">
        <div class="kpi-value">{value}</div>
        <div class="kpi-label">{title}</div>
        {trend_html}
    </div>
    """

def create_glass_card(content):
    return f"""
    <div class="glass-card">
        {content}
    </div>
    """
