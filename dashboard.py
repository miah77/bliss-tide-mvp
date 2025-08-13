import streamlit as st
import pandas as pd
import plotly.express as px
from analysis import analyze_trends, compute_fields
from utils import project_path
from alerts import send_test_email

def load_dataframe(upload):
    if upload is not None:
        df = pd.read_csv(upload)
    else:
        df = pd.read_csv(project_path('sample_data','cot_sample.csv'))
    # Normalize expected columns
    cols = {c.lower(): c for c in df.columns}
    # Force lower-case columns
    df.columns = [c.lower() for c in df.columns]
    # Minimal schema check
    needed = {'date','pair','trader_group','long','short'}
    missing = needed - set(df.columns)
    if missing:
        st.error(f"Missing columns: {', '.join(sorted(missing))}")
    return df

def render():
    st.title('Bliss Tide — COT FX Analytics (MVP)')

    st.sidebar.header('Data')
    upload = st.sidebar.file_uploader('Upload COT CSV', type=['csv'])
    df = load_dataframe(upload)

    # Filters
    df = compute_fields(df)
    pairs = ['All'] + sorted(df['pair'].dropna().unique().tolist())
    groups = ['All'] + sorted(df['trader_group'].dropna().unique().tolist())
    pair = st.sidebar.selectbox('Pair', pairs)
    group = st.sidebar.selectbox('Trader Group', groups)

    if pair != 'All':
        df = df[df['pair']==pair]
    if group != 'All':
        df = df[df['trader_group']==group]

    if 'date' in df.columns:
        df['date'] = pd.to_datetime(df['date'], errors='coerce')
        min_d, max_d = df['date'].min(), df['date'].max()
        if pd.notna(min_d) and pd.notna(max_d):
            dater = st.sidebar.date_input('Date Range', [min_d, max_d])
            if isinstance(dater, (list,tuple)) and len(dater)==2:
                df = df[(df['date']>=pd.to_datetime(dater[0])) & (df['date']<=pd.to_datetime(dater[1]))]

    st.subheader('Trend Summary')
    summary = analyze_trends(df)
    if not summary.empty:
        # Color bias
        def color_bias(val):
            color = '#43A047' if val=='Long' else ('#E53935' if val=='Short' else '#9E9E9E')
            return f'color: {color}; font-weight:600'
        st.dataframe(summary.style.applymap(color_bias, subset=['bias']), use_container_width=True)
    else:
        st.info('No rows to summarize.')

    st.subheader('Net Positions Over Time')
    if {'date','net','pair','trader_group'}.issubset(df.columns):
        fig = px.line(df.sort_values('date'), x='date', y='net', color='pair', line_group='trader_group', hover_data=['trader_group','long','short','open_interest'] if 'open_interest' in df.columns else ['trader_group','long','short'])
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning('Required columns not present to draw chart.')

    with st.expander('Email Test'):
        to_email = st.text_input('Send test alert to:', value='you@example.com')
        if st.button('Send Test Alert'):
            body = summary.to_html(index=False) if not summary.empty else '<p>No summary rows.</p>'
            mode = send_test_email(to_email, f'<h3>Test — COT Bias</h3>{body}')
            st.success(f'Test alert sent via {mode}.')

    st.subheader('Data Preview')
    st.dataframe(df, use_container_width=True)
