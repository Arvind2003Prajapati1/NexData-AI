import pandas as pd
import numpy as np
import streamlit as st

@st.cache_data(show_spinner=False)
def generate_insights(df, top_n=1):
    """Generates a list of textual insights computationally."""
    insights = []
    
    if df is None or df.empty:
        return ["Dataset is empty. Cannot generate insights."]
        
    num_cols = df.select_dtypes(include=[np.number]).columns
    cat_cols = df.select_dtypes(include=['object', 'category']).columns
    
    # 1. Max Analysis with context grouping — deduplicated by normalized name
    if len(cat_cols) > 0 and len(num_cols) > 0:
        label_col = cat_cols[0]  # First categorical column used as Name/ID
        # leaderboard: key = normalized name (stripped+lowered), value = dict with display_name, achievements, best_rank
        leaderboard = {}  # {norm_name: {"display": name, "metrics": {col: (val, rank_str)}, "best_rank": int}}

        for col in num_cols[:5]:  # Check top 5 numerical columns
            try:
                seen_in_col = set()  # prevent same person appearing twice in one column
                top_indices = df[col].nlargest(top_n).index
                for rank, idx in enumerate(top_indices):
                    val = df.loc[idx, col]
                    if not pd.notna(val) or val == 0:
                        continue
                    raw_name = str(df.loc[idx, label_col])
                    norm_name = raw_name.strip().lower()

                    if norm_name in seen_in_col:
                        continue  # skip duplicate rows for same person in this column
                    seen_in_col.add(norm_name)

                    if norm_name not in leaderboard:
                        leaderboard[norm_name] = {"display": raw_name.strip(), "metrics": {}, "best_rank": rank}
                    else:
                        leaderboard[norm_name]["best_rank"] = min(leaderboard[norm_name]["best_rank"], rank)

                    rank_label = "🥇 #1" if rank == 0 else f"#{rank+1}"
                    leaderboard[norm_name]["metrics"][col] = (val, rank_label)
            except:
                pass

        # Sort by best_rank so top performers appear first, then cap to top_n
        sorted_board = sorted(leaderboard.values(), key=lambda x: x["best_rank"])[:top_n]

        for serial, entry in enumerate(sorted_board, start=1):
            name = entry["display"]
            parts = [f"**{col}** → {val:,.2f} ({rlabel})" for col, (val, rlabel) in entry["metrics"].items()]
            line = " | ".join(parts)
            insights.append(f"{serial}. **{name}** — {line}")

    else:
        # Fallback if no named/categorical column exists
        for col in num_cols[:3]:
            try:
                top_vals = df[col].nlargest(top_n)
                vals_str = ", ".join([f"{v:,.2f}" for v in top_vals])
                insights.append(f"Top {top_n} values for **{col}**: {vals_str}.")
            except:
                pass

    # 2. Correlation Analysis
    if len(num_cols) >= 2:
        try:
            corr_matrix = df[num_cols].corr()
            corr_pairs = corr_matrix.unstack().sort_values(ascending=False).drop_duplicates()
            for (col1, col2), val in corr_pairs.items():
                if col1 != col2 and abs(val) > 0.65:
                    ctype = "strong positive" if val > 0 else "strong negative"
                    insights.append(f"Correlation Detected: There is a **{ctype} correlation** ({val:.2f}) between **{col1}** and **{col2}**.")
                    break # Just grab the top correlation
        except:
            pass

    # 3. Categorical Dominance
    for col in cat_cols[:2]:
        try:
            val_counts = df[col].value_counts()
            if len(val_counts) > 0:
                top_val = val_counts.index[0]
                top_pct = (val_counts.iloc[0] / len(df)) * 100
                if top_pct > 40:
                    insights.append(f"Dominant Category: **{top_val}** makes up {top_pct:.1f}% of all entries in **{col}**.")
        except:
            pass
            
    if not insights:
        insights.append("The dataset is relatively uniform. No major statistical spikes were detected automatically.")
        
    return insights

def ask_data_question(df, query):
    """
    Simulates AI data chat using keyword matching and Pandas operations.
    """
    query = query.lower()
    
    if df is None or df.empty:
        return "The dataset is empty."
        
    num_cols = df.select_dtypes(include=[np.number]).columns.str.lower()
    cat_cols = df.select_dtypes(include=['object', 'category']).columns.str.lower()
    all_cols = df.columns.str.lower()
    
    col_map = {c.lower(): c for c in df.columns}
    
    # Parse generic intent
    if "rows" in query or "size" in query or "how many" in query:
        return f"There are **{len(df):,}** total rows in the dataset."
    
    if "columns" in query:
        return f"The dataset features **{len(df.columns)}** columns: {', '.join(df.columns)}."

    # Pattern 1: Highest/Top/Max Value
    if any(q in query for q in ['highest', 'max', 'maximum', 'top', 'most']):
        for col in num_cols:
            if col in query:
                orig_col = col_map[col]
                idx = df[orig_col].idxmax()
                val = df[orig_col].max()
                
                ctx = ""
                if len(cat_cols) > 0:
                    orig_cat = col_map[cat_cols[0]]
                    ctx = f" from **{df.loc[idx, orig_cat]}**"
                    
                return f"The highest **{orig_col}** is **{val:,.2f}**{ctx}."
                
    # Pattern 2: Lowest/Min Value
    if any(q in query for q in ['lowest', 'min', 'minimum', 'bottom', 'least']):
        for col in num_cols:
            if col in query:
                orig_col = col_map[col]
                idx = df[orig_col].idxmin()
                val = df[orig_col].min()
                
                ctx = ""
                if len(cat_cols) > 0:
                    orig_cat = col_map[cat_cols[0]]
                    ctx = f" from **{df.loc[idx, orig_cat]}**"
                    
                return f"The lowest **{orig_col}** is **{val:,.2f}**{ctx}."
                
    # Pattern 3: Average/Mean Value
    if any(q in query for q in ['average', 'mean']):
        for col in num_cols:
            if col in query:
                orig_col = col_map[col]
                val = df[orig_col].mean()
                return f"The average **{orig_col}** is **{val:,.2f}**."

    # Pattern 4: Total/Sum
    if any(q in query for q in ['total', 'sum']):
        for col in num_cols:
            if col in query:
                orig_col = col_map[col]
                val = df[orig_col].sum()
                return f"The total sum of **{orig_col}** is **{val:,.2f}**."

    return "I couldn't quite understand that query. Try asking for the **'highest [column]'**, **'average [column]'**, **'total [column]'**, or **'how many rows'**."
