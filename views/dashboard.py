import streamlit as st
from utils.visualizer import get_categorical_columns, get_numerical_columns, plot_bar_chart, plot_line_chart, plot_histogram, plot_pie_chart

def show_dashboard():
    st.markdown("<h1 style='font-size: 2.5rem; margin-bottom: 8px;'>Interactive Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; margin-bottom: 30px;'>Visualize and explore your data with AI-powered insights</p>", unsafe_allow_html=True)
    
    if st.session_state.data is None:
        st.warning("Please upload a dataset from the 'Upload & Clean' page first.")
        return
        
    # Use cleaned data if available, else raw data
    df = st.session_state.cleaned_data if st.session_state.cleaned_data is not None else st.session_state.data
    
    # Initialize variables that were removed with filtering
    df_filtered = df.copy()
    filter_cols = []
    
    # Empty data protection
    if df.empty:
        st.error("❌ No data available. Please upload a valid dataset.")
        st.stop()
    
    cat_cols = get_categorical_columns(df)
    num_cols = get_numerical_columns(df)
                
            
    # --- AUTO VISUALIZATIONS ---
    st.markdown("<h3 class='gradient-text'>Auto Visualizations</h3>", unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("<div class='glass-card'><h4>Categorical Analysis</h4>", unsafe_allow_html=True)
        if cat_cols:
            selected_cat = st.selectbox("Select Categorical Feature", cat_cols, index=0)
            
            # Sub-tab for charts
            tab1, tab2 = st.tabs(["📊 Bar Chart", "🍩 Pie Chart"])
            with tab1:
                st.plotly_chart(plot_bar_chart(df, selected_cat), width='stretch')
            with tab2:
                st.plotly_chart(plot_pie_chart(df, selected_cat), width='stretch')
        else:
            st.info("No categorical columns detected for analysis.")
        st.markdown("</div>", unsafe_allow_html=True)
            
    with col2:
        st.markdown("<div class='glass-card'><h4>Numerical Distribution</h4>", unsafe_allow_html=True)
        if num_cols:
            selected_num = st.selectbox("Select Numerical Feature", num_cols, index=0)
            st.plotly_chart(plot_histogram(df, selected_num), width='stretch')
        else:
            st.info("No numerical columns detected for distribution.")
        st.markdown("</div>", unsafe_allow_html=True)

    # --- TREND ANALYSIS ---
    # Only show this section if a date/time column is actually present
    possible_time_cols = [c for c in df.columns if 'date' in c.lower() or 'time' in c.lower() or 'year' in c.lower() or df[c].dtype == 'datetime64[ns]']
    
    if possible_time_cols and num_cols:
        st.markdown("<h3 class='gradient-text'>Trend Analysis</h3>", unsafe_allow_html=True)
        
        # Auto-select first date column and first metric
        time_col = possible_time_cols[0] if possible_time_cols else None
        metric_col = num_cols[0] if num_cols else None
            
        try:
            df_time = df.sort_values(by=time_col)
            st.plotly_chart(plot_line_chart(df_time, time_col, metric_col), width='stretch')
        except Exception as e:
            st.warning(f"Could not generate time series: {e}")
    
    st.markdown("<br><hr>", unsafe_allow_html=True)
    st.markdown("<h3 class='gradient-text'>Export Report</h3>", unsafe_allow_html=True)
    
    report_text = f"NexData AI - Analytics Summary Report\n" + "="*40 + "\n\n"
    report_text += f"Total Rows Analyzed: {len(df)}\nTotal Columns: {len(df.columns)}\n\n"
    report_text += "Applied Filters:\n- None\n"
        
    st.download_button(
        label="📄 Download Summary Report (TXT)",
        data=report_text,
        file_name="nexdata_summary_report.txt",
        mime="text/plain",
        width='stretch'
    )

