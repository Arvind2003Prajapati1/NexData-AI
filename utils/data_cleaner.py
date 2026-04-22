import pandas as pd
import numpy as np
import streamlit as st

@st.cache_data(show_spinner=False)
def generate_summary(df):
    """Generates a summary of the dataframe statistics."""
    
    # Calculate case-insensitive duplicates
    temp_df = df.copy()
    for col in temp_df.select_dtypes(include=['object', 'category']).columns:
        temp_df[col] = temp_df[col].astype(str).str.lower()
    duplicates_count = temp_df.duplicated().sum()
    
    summary = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": df.isnull().sum().sum(),
        "duplicates": duplicates_count,
        "numerical_cols": len(df.select_dtypes(include=[np.number]).columns),
        "categorical_cols": len(df.select_dtypes(include=['object', 'category']).columns)
    }
    return summary

@st.cache_data(show_spinner="Cleaning Data...")
def auto_clean_data(df, strategy="mean"):
    """
    Automatically handle missing values, case-insensitive duplicates, and fix datatypes.
    strategies: "mean", "median", "mode", "drop"
    """
    df_clean = df.copy()
    
    # 1. Remove duplicates case-insensitively
    temp_df = df_clean.copy()
    for col in temp_df.select_dtypes(include=['object', 'category']).columns:
        temp_df[col] = temp_df[col].astype(str).str.lower()
        
    df_clean = df_clean.loc[~temp_df.duplicated()].copy()
    
    # 2. Convert datatypes
    for col in df_clean.columns:
        # Try to convert to numeric if it's currently object but contains numbers
        if df_clean[col].dtype == 'object':
            try:
                df_clean[col] = pd.to_numeric(df_clean[col])
            except (ValueError, TypeError):
                # Try datetime conversion
                try:
                    df_clean[col] = pd.to_datetime(df_clean[col], format='mixed', errors='coerce')
                except (ValueError, TypeError):
                    pass
        
    # 3. Handle missing values — context-aware (pattern-based fill)
    for col in df_clean.columns:
        if df_clean[col].isnull().sum() > 0:
            if strategy == "drop":
                df_clean = df_clean.dropna(subset=[col])
            elif strategy == "smart":
                # Forward-fill then backward-fill: uses nearest real neighbor value
                df_clean[col] = df_clean[col].ffill().bfill()
            else:
                if pd.api.types.is_numeric_dtype(df_clean[col]):
                    if strategy == "mean":
                        df_clean[col] = df_clean[col].ffill().bfill()
                        # Only fill any remaining gaps (edges) with mean
                        df_clean[col] = df_clean[col].fillna(round(df_clean[col].mean(), 2))
                    elif strategy == "median":
                        df_clean[col] = df_clean[col].ffill().bfill()
                        df_clean[col] = df_clean[col].fillna(round(df_clean[col].median(), 2))
                    elif strategy == "mode":
                        df_clean[col] = df_clean[col].ffill().bfill()
                        mode_vals = df_clean[col].mode()
                        df_clean[col] = df_clean[col].fillna(mode_vals[0] if not mode_vals.empty else 0)
                else:
                    # For text/categorical: forward-fill then backward-fill (adjacent row values)
                    df_clean[col] = df_clean[col].ffill().bfill()
                    # Absolute fallback if entire column is empty
                    mode_val = df_clean[col].mode()
                    fill_val = mode_val[0] if not mode_val.empty else "Unknown"
                    df_clean[col] = df_clean[col].fillna(fill_val)
                    
    # Reset Pandas Index (which serves as the default Serial Number in views)
    df_clean = df_clean.reset_index(drop=True)
    
    # Automatically re-number any column that acts as a Serial Number
    sn_cols = ['s.no', 'sr.no', 'serial number', 'serial no', 'id', 'index', 'sn', 's no', 's.no.']
    for col in df_clean.columns:
        if str(col).lower().strip() in sn_cols:
            df_clean[col] = range(1, len(df_clean) + 1)
            
    return df_clean
