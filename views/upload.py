import streamlit as st
import pandas as pd
from utils.data_cleaner import generate_summary, auto_clean_data
from utils.css_styles import create_kpi_card, create_glass_card

def show_upload_page():
    st.markdown("<h1 style='font-size: 2rem; margin: 0 0 8px 0; padding: 0; line-height: 1.2;'>Upload & Clean Data</h1>", unsafe_allow_html=True)
    st.markdown("<p style='color: #94a3b8; margin: 0 0 20px 0; padding: 0; font-size: 0.9rem;'>Upload your CSV or Excel file to start analyzing</p>", unsafe_allow_html=True)
    
    # Handle success message
    if 'success_message' in st.session_state:
        st.success(st.session_state.success_message)
        del st.session_state.success_message
    
    # File Uploader with custom label
    uploaded_file = st.file_uploader(
        "Drop your file here or click to browse", 
        type=['csv', 'xlsx', 'xls']
    )
    
    if uploaded_file is not None:
        # Strict file type validation
        if not uploaded_file.name.endswith(('.csv', '.xlsx', '.xls')):
            st.error("❌ Invalid file type. Upload CSV or Excel only.")
            st.stop()

        # File size limit (10MB)
        if uploaded_file.size > 10 * 1024 * 1024:
            st.error("❌ File too large (Max 10MB). Please upload a smaller file.")
            st.stop()

        try:
            # Load Data with error handling for corrupted files
            if uploaded_file.name.endswith('.csv'):
                df = pd.read_csv(uploaded_file)
            else:
                df = pd.read_excel(uploaded_file)
                
            # Validate dataframe is not empty or corrupted
            if df.empty:
                st.error("❌ The file appears to be empty. Please upload a valid dataset.")
                st.stop()
                
            # Store in session state
            if st.session_state.filename != uploaded_file.name:
                st.session_state.data = df
                st.session_state.cleaned_data = None
                st.session_state.filename = uploaded_file.name
                # Show success message
                st.session_state.success_message = f"✅ File '{uploaded_file.name}' successfully loaded! ({len(df):,} rows, {len(df.columns):,} columns)"
                
        except pd.errors.EmptyDataError:
            st.error("❌ The file is empty. Please upload a valid CSV or Excel file with data.")
            st.stop()
        except pd.errors.ParserError:
            st.error("❌ Error parsing the file. The file may be corrupted or improperly formatted.")
            st.stop()
        except Exception as e:
            st.error(f"❌ Error reading file: {str(e)}")
            st.stop()
    else:
        # Empty State - No file uploaded yet
        if st.session_state.data is None:
            st.markdown("""
            <div style="text-align: center; margin-top: 60px; padding: 40px;">
                <div style="font-size: 3rem; margin-bottom: 20px;">📁</div>
                <div style="font-size: 1.5rem; font-weight: 700; color: #f8fafc; margin-bottom: 12px;">No Data Yet</div>
                <div style="color: #94a3b8; font-size: 1rem;">Upload a file to get started</div>
            </div>
            """, unsafe_allow_html=True)

            feature_cards = [
                ("🧹", "AI Cleaning", "Auto-fix missing values & duplicates"),
                ("📈", "Visualizations", "Beautiful charts & dashboards"),
                ("🤖", "AI Insights", "Smart analysis & discoveries"),
            ]
            card_cols = st.columns(3)
            for col, (icon, title, desc) in zip(card_cols, feature_cards):
                with col:
                    st.markdown(
                        f"""
                        <div style="text-align: center; padding: 20px; background: rgba(30,41,59,0.4);
                                    border-radius: 16px; border: 1px solid rgba(255,255,255,0.05); height: 100%;">
                            <div style="font-size: 2rem; margin-bottom: 12px;">{icon}</div>
                            <div style="font-weight: 600; color: #f8fafc; margin-bottom: 8px;">{title}</div>
                            <div style="font-size: 0.85rem; color: #94a3b8;">{desc}</div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
            return
            
    # If data is loaded
    if st.session_state.data is not None:
        raw_df = st.session_state.data
        
        # Empty data protection
        if raw_df is None or raw_df.empty:
            st.error("❌ No data available. Please upload a valid dataset.")
            st.stop()
            
        summary = generate_summary(raw_df)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Dataset Overview Section
        st.markdown("<h3 class='gradient-text'>Dataset Overview</h1>", unsafe_allow_html=True)
        
        # KPI Cards for Summary
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.markdown(create_kpi_card("Rows", f"{summary['rows']:,}"), unsafe_allow_html=True)
        with col2:
            st.markdown(create_kpi_card("Columns", f"{summary['columns']:,}"), unsafe_allow_html=True)
        with col3:
            st.markdown(create_kpi_card("Missing Values", f"{summary['missing_values']:,}"), unsafe_allow_html=True)
        with col4:
            st.markdown(create_kpi_card("Duplicates", f"{summary['duplicates']:,}"), unsafe_allow_html=True)
            
        st.markdown("<br>", unsafe_allow_html=True)
        
        # Data Preview Expander
        with st.expander("🔍 Preview Raw Data"):
            st.dataframe(raw_df.head(100), width='stretch')
            
            st.markdown("#### Column Datatypes")
            dtypes_df = pd.DataFrame(raw_df.dtypes, columns=['Type']).reset_index()
            dtypes_df.columns = ['Column Name', 'Datatype']
            dtypes_df['Datatype'] = dtypes_df['Datatype'].astype(str)
            st.dataframe(dtypes_df, width='stretch')
            
        st.markdown("<br><hr>", unsafe_allow_html=True)
        
        # AI Data Cleaning Section
        st.markdown("<h3 class='gradient-text'>🧹 AI Data Cleaning</h1>", unsafe_allow_html=True)
        
        st.markdown("""
        <div class="glass-card" style="padding: 15px;">
            Let the AI engine automatically clean your dataset by fixing missing values, dropping duplicates, and correcting datatypes.
        </div>
        """, unsafe_allow_html=True)
        
        col_clean1, col_clean2 = st.columns(2)
        
        with col_clean1:
            missing_val_strategy = st.selectbox(
                "Missing Value Strategy",
                ["Smart (Context-Aware)", "Mean (Average)", "Median", "Mode (Most Frequent)", "Drop Rows"],
                help="Smart fill uses neighboring row values to fill missing cells naturally."
            )
            
        # Use cleaned data if available to avoid showing already dropped columns
        current_df = st.session_state.cleaned_data if st.session_state.cleaned_data is not None else raw_df
        
        with col_clean2:
            cols_to_drop = st.multiselect(
                "Select Columns to Delete",
                options=current_df.columns,
                help="These columns will be permanently removed from the cleaned dataset."
            )
            
            # Dedicated Delete Button for immediate action
            if st.button("🗑️ Delete Selected Now", key="del_cols_btn"):
                if cols_to_drop:
                    st.session_state.cleaned_data = current_df.drop(columns=cols_to_drop, errors='ignore')
                    st.rerun()
                else:
                    st.warning("Please select at least one column from the dropdown above!")
            
        # Map choice to exact function arg
        strategy_map = {
            "Smart (Context-Aware)": "smart",
            "Mean (Average)": "mean",
            "Median": "median",
            "Mode (Most Frequent)": "mode",
            "Drop Rows": "drop"
        }
        
        st.markdown("<br>", unsafe_allow_html=True)
        # ── ACTIVITY LOG ─────────────────────────────────────
        if "cleaning_log" not in st.session_state:
            st.session_state.cleaning_log = []
        
        # Initialize loading states
        if "reverting" not in st.session_state:
            st.session_state.reverting = False
        if "cleaning" not in st.session_state:
            st.session_state.cleaning = False
            
        btn1, btn2 = st.columns(2)
        
        with btn1:
            if st.button("↩️ Revert to Original", width='stretch', disabled=st.session_state.reverting):
                st.session_state.reverting = True
                st.session_state.cleaned_data = None
                st.session_state.cleaning_log.append("🔄 **Reverted** — Dataset reset to original uploaded file.")
                # Limit activity log to 50 entries
                if len(st.session_state.cleaning_log) > 50:
                    st.session_state.cleaning_log = st.session_state.cleaning_log[-50:]
                st.session_state.reverting = False
                st.rerun()
                
        with btn2:
            if st.button("✨ Auto Clean Dataset", width='stretch', disabled=st.session_state.cleaning):
                st.session_state.cleaning = True
                with st.spinner("AI is cleaning and optimizing your data..."):
                    # Empty data protection
                    if current_df is None or current_df.empty:
                        st.error("❌ No data to clean!")
                        st.session_state.cleaning = False
                        st.stop()
                    cleaned = auto_clean_data(current_df, strategy=strategy_map[missing_val_strategy])
                    dropped_note = ""
                    if cols_to_drop:
                        cleaned = cleaned.drop(columns=cols_to_drop, errors='ignore')
                        dropped_note = f" | Deleted columns: `{'`, `'.join(cols_to_drop)}`"
                    st.session_state.cleaned_data = cleaned
                    rows_removed = len(current_df) - len(cleaned)
                    st.session_state.cleaning_log.append(
                        f"✅ **Cleaned** — Strategy: `{missing_val_strategy}` | Rows removed: `{rows_removed}`{dropped_note}"
                    )
                    # Limit activity log to 50 entries
                    if len(st.session_state.cleaning_log) > 50:
                        st.session_state.cleaning_log = st.session_state.cleaning_log[-50:]
                st.session_state.cleaning = False
                st.rerun()

        # ── DATA STATE DISPLAY ────────────────────────────────
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<h3 class='gradient-text'>Current Data State</h3>", unsafe_allow_html=True)

        # Always show the current active data
        active_df = st.session_state.cleaned_data if st.session_state.cleaned_data is not None else raw_df
        active_label = "✅ **Cleaned Dataset** (Active)" if st.session_state.cleaned_data is not None else "📂 **Original Dataset** (No cleaning applied yet)"
        
        st.markdown(f"**Showing:** {active_label}")

        # Side-by-side stats
        active_summary = generate_summary(active_df)
        kc1, kc2, kc3, kc4 = st.columns(4)
        with kc1:
            st.markdown(create_kpi_card("Total Rows", f"{active_summary['rows']:,}"), unsafe_allow_html=True)
        with kc2:
            st.markdown(create_kpi_card("Total Columns", f"{active_summary['columns']:,}"), unsafe_allow_html=True)
        with kc3:
            st.markdown(create_kpi_card("Missing Values", f"{active_summary['missing_values']:,}"), unsafe_allow_html=True)
        with kc4:
            st.markdown(create_kpi_card("Duplicates", f"{active_summary['duplicates']:,}"), unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        
        # --- SEARCH FILTER - Vectorized for performance with row limit ---
        search_query = st.text_input("🔍 Search in dataset (searches all columns)", placeholder="e.g. Manish, 50000, Mumbai...")
        
        display_df = active_df.copy()
        
        # Limit large dataset search
        if len(display_df) > 10000:
            st.warning("⚠️ Large dataset - showing first 10,000 rows for performance")
            display_df = display_df.head(10000)
        
        if search_query:
            # Vectorized search for better performance
            mask = display_df.astype(str).apply(
                lambda col: col.str.contains(search_query, case=False, na=False)
            ).any(axis=1)
            display_df = display_df[mask]
            st.caption(f"Found **{len(display_df)}** matching rows.")
        
        # Full scrollable data table
        st.dataframe(display_df, width='stretch', height=400)
        
        # --- MODIFY / EDIT DATA ---
        # Initialize loading state
        if "saving_changes" not in st.session_state:
            st.session_state.saving_changes = False
            
        # Initialize editor state
        if 'editor_expanded' not in st.session_state:
            st.session_state.editor_expanded = False
        if 'editor_has_changes' not in st.session_state:
            st.session_state.editor_has_changes = False
            
        with st.expander("✏️ Modify Data (Inline Editor)", expanded=st.session_state.editor_expanded):
            st.info("Edit any cell directly in the table below. Click **Save Changes** when done.")
            edited_df = st.data_editor(active_df, width='stretch', num_rows="dynamic", key="data_editor_main")
            
            # Check if data has been edited
            if not edited_df.equals(active_df):
                st.session_state.editor_has_changes = True
                st.session_state.editor_expanded = True  # Keep open when there are changes
            
            if st.button("💾 Save Changes", key="save_edit_btn", disabled=st.session_state.saving_changes):
                st.session_state.saving_changes = True
                
                # Data editor validation
                try:
                    edited_df = edited_df.infer_objects()
                except Exception as e:
                    st.error(f"❌ Invalid data format: {str(e)}")
                    st.session_state.saving_changes = False
                    st.stop()
                
                # Empty data protection
                if edited_df is None or edited_df.empty:
                    st.error("❌ Cannot save empty data!")
                    st.session_state.saving_changes = False
                    st.stop()
                
                # Reset index after any row deletions
                edited_df = edited_df.reset_index(drop=True)
                # Re-number serial columns to keep sequence continuous
                sn_cols = ['s.no', 'sr.no', 'serial number', 'serial no', 'id', 'index', 'sn', 's no', 's.no.']
                for col in edited_df.columns:
                    if str(col).lower().strip() in sn_cols:
                        edited_df[col] = range(1, len(edited_df) + 1)
                st.session_state.cleaned_data = edited_df.copy()
                st.session_state.cleaning_log.append("✏️ **Modified** — Data manually edited using the inline editor.")
                # Limit activity log to 50 entries
                if len(st.session_state.cleaning_log) > 50:
                    st.session_state.cleaning_log = st.session_state.cleaning_log[-50:]
                
                st.session_state.saving_changes = False
                st.session_state.editor_expanded = False  # Close expander after save
                st.session_state.editor_has_changes = False  # Reset change tracking
                st.rerun()

        # Show differences if cleaned version exists
        if st.session_state.cleaned_data is not None:
            st.markdown("<br>", unsafe_allow_html=True)
            st.markdown("#### 🔍 Before vs After Comparison")
            cmp1, cmp2 = st.columns(2)
            with cmp1:
                st.info(f"**Original Rows:** {summary['rows']:,}")
                st.info(f"**Original Missing:** {summary['missing_values']:,}")
                st.info(f"**Original Duplicates:** {summary['duplicates']:,}")
                st.info(f"**Original Columns:** {summary['columns']:,}")
            with cmp2:
                st.success(f"**Cleaned Rows:** {active_summary['rows']:,}")
                st.success(f"**Cleaned Missing:** {active_summary['missing_values']:,}")
                st.success(f"**Cleaned Duplicates:** {active_summary['duplicates']:,}")
                st.success(f"**Cleaned Columns:** {active_summary['columns']:,}")
                
            # Download
            csv = active_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Cleaned Dataset (CSV)",
                data=csv,
                file_name=f"cleaned_{st.session_state.filename}",
                mime="text/csv"
            )
            
            # Color-code each event type
            color_map = {
                "✅": "#22c55e",   # green for clean
                "🔄": "#f59e0b",   # amber for revert
                "✏️": "#818cf8",   # purple for edit
                "🗑️": "#ef4444",   # red for delete
            }

            for i, entry in enumerate(reversed(st.session_state.cleaning_log)):
                serial = len(st.session_state.cleaning_log) - i
                icon = entry.split(" ")[0]
                color = color_map.get(icon, "#38bdf8")
                
                st.markdown(
                    f"""
                    <div style="
                        display: flex; align-items: flex-start; gap: 14px;
                        padding: 14px 18px; margin-bottom: 10px;
                        background: rgba(30,41,59,0.55);
                        border-radius: 12px;
                        border-left: 4px solid {color};
                        backdrop-filter: blur(8px);
                    ">
                        <div style="
                            min-width: 28px; height: 28px; border-radius: 50%;
                            background: {color}22; color: {color};
                            display: flex; align-items: center; justify-content: center;
                            font-weight: 700; font-size: 0.8rem; flex-shrink: 0;
                        ">#{serial}</div>
                        <div style="color: #e2e8f0; font-size: 0.92rem; line-height: 1.6;">{entry}</div>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

