import plotly.express as px
import pandas as pd
import numpy as np
import streamlit as st

@st.cache_data(show_spinner=False)
def get_categorical_columns(df):
    """Returns a list of categorical and object column names."""
    return df.select_dtypes(include=['object', 'category', 'bool']).columns.tolist()

@st.cache_data(show_spinner=False)
def get_numerical_columns(df):
    """Returns a list of numerical column names."""
    return df.select_dtypes(include=[np.number]).columns.tolist()

@st.cache_data(show_spinner=False)
def plot_bar_chart(df, cat_col, num_col=None):
    """Generates a bar chart."""
    if num_col:
        # Aggregate by mean or sum if numerical column provided
        agg_df = df.groupby(cat_col, as_index=False)[num_col].mean().head(20) # Limit to top 20 for readability
        fig = px.bar(agg_df, x=cat_col, y=num_col, title=f"Average {num_col} by {cat_col}", template="plotly_dark", color=cat_col)
    else:
        val_counts = df[cat_col].value_counts().reset_index().head(20)
        val_counts.columns = [cat_col, 'Count']
        fig = px.bar(val_counts, x=cat_col, y='Count', title=f"Distribution of {cat_col}", template="plotly_dark", color=cat_col)
        
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(t=40, r=20, l=20, b=40))
    return fig

@st.cache_data(show_spinner=False)
def plot_line_chart(df, date_col, num_col):
    """Generates a line chart for time series data."""
    # group by date if multiple entries per date exist
    agg_df = df.groupby(date_col, as_index=False)[num_col].mean()
    fig = px.line(agg_df, x=date_col, y=num_col, title=f"Trend of {num_col} over time", template="plotly_dark")
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(t=40, r=20, l=20, b=40))
    fig.update_traces(line_color='#3b82f6', line_width=3)
    return fig

@st.cache_data(show_spinner=False)
def plot_histogram(df, num_col):
    """Generates an enhanced histogram with box plot and mean/median markers."""
    series = df[num_col].dropna()
    mean_val = series.mean()
    median_val = series.median()

    fig = px.histogram(
        df, x=num_col,
        title=f"Distribution of {num_col}",
        template="plotly_dark",
        nbins=20,
        marginal="box",          # adds a small box-plot on top
        color_discrete_sequence=['#818cf8'],
        opacity=0.85
    )

    # Style the bars with a border
    fig.update_traces(marker_line_color='#c084fc', marker_line_width=1.2)

    # Mean vertical line
    fig.add_vline(
        x=mean_val, line_dash="dash", line_color="#38bdf8", line_width=2,
        annotation_text=f"Mean: {mean_val:,.1f}",
        annotation_position="top right",
        annotation_font_color="#38bdf8"
    )

    # Median vertical line
    fig.add_vline(
        x=median_val, line_dash="dot", line_color="#f472b6", line_width=2,
        annotation_text=f"Median: {median_val:,.1f}",
        annotation_position="top left",
        annotation_font_color="#f472b6"
    )

    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=60, r=20, l=20, b=40),
        xaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)'),
        yaxis=dict(showgrid=True, gridcolor='rgba(255,255,255,0.05)', title="Count"),
        bargap=0.05,
        showlegend=False
    )
    return fig

@st.cache_data(show_spinner=False)
def plot_pie_chart(df, cat_col):
    """Generates a pie/donut chart."""
    val_counts = df[cat_col].value_counts().reset_index().head(10) # Top 10 categories
    val_counts.columns = [cat_col, 'Count']
    fig = px.pie(val_counts, names=cat_col, values='Count', title=f"Proportions: {cat_col}", template="plotly_dark", hole=0.5, color_discrete_sequence=px.colors.sequential.Plasma)
    fig.update_layout(paper_bgcolor='rgba(0,0,0,0)', plot_bgcolor='rgba(0,0,0,0)', margin=dict(t=40, r=20, l=20, b=40))
    return fig
