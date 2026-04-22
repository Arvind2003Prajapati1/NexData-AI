import streamlit as st
import time
from utils.ai_engine import generate_insights

def show_ai_insights():
    st.markdown("<h1 style='font-size: 2.5rem; margin-bottom: 8px;'>AI Insights</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; margin-bottom: 30px;'>Discover hidden patterns and intelligent insights from your data</p>", unsafe_allow_html=True)
    
    st.markdown("""
    <div style="background: rgba(56,189,248,0.08); border: 1px solid rgba(56,189,248,0.15); 
                border-radius: 12px; padding: 16px 20px; margin-bottom: 25px;">
        <div style="display: flex; align-items: center; gap: 12px;">
            <span style="font-size: 1.5rem;">🔒</span>
            <div>
                <div style="color: #38bdf8; font-weight: 600; font-size: 0.9rem;">100% Local & Secure</div>
                <div style="color: #94a3b8; font-size: 0.8rem;">Your data never leaves your machine</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    if st.session_state.data is None:
        st.warning("Please upload a dataset from the 'Upload & Clean' page first.")
        return
        
    df = st.session_state.cleaned_data if st.session_state.cleaned_data is not None else st.session_state.data
    
    # Empty data protection
    if df is None or df.empty:
        st.error("❌ No data available. Please upload a valid dataset.")
        st.stop()
    
    # Initialize loading state
    if "generating_insights" not in st.session_state:
        st.session_state.generating_insights = False
    
    # Slider to dictate how many top entities to discover
    top_n = st.slider("Select depth of analysis (Top N performers per metric)", min_value=1, max_value=10, value=1)
    
    if st.button("✨ Generate AI Insights", width='stretch', disabled=st.session_state.generating_insights):
        st.session_state.generating_insights = True
        
        with st.spinner("Synthesizing insights instantly..."):
            insights = generate_insights(df, top_n)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Combine all insights into one markdown bulleted list
        md_list = ""
        for insight in insights:
            md_list += f"- 💡 {insight}\n"
            
        # Render a single glass-card containing the entire list with scroll
        st.markdown(
            f"""
<div style="max-height: 400px; overflow-y: auto;">
    <div class="glass-card" style="padding: 25px; border-left: 4px solid #818cf8; animation: slideIn 0.3s ease-in-out forwards;">
        <h3 style="margin-top: 0; margin-bottom: 20px; color: #818cf8;">✨ Data Analysis Discoveries</h3>

{md_list}

    </div>
</div>
            """, 
            unsafe_allow_html=True
        )
            
        st.success(f"Generated {len(insights)} key insights.")
        st.session_state.generating_insights = False
