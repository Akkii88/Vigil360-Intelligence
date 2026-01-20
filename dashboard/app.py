import streamlit as st
import pandas as pd
import json
import os
import time
import altair as alt
from datetime import datetime

# Set page config for a premium, wide feel
st.set_page_config(
    page_title="Vigil360 | Financial Crime Intelligence",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Custom CSS for Light UI
st.markdown("""
    <style>
    /* Global Styles */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    .stApp {
        background: #f8fafc;
        color: #1e293b;
    }

    /* Padding and Spacing Optimization */
    .block-container {
        padding-top: 2rem !important;
        padding-bottom: 2rem !important;
        padding-left: 3rem !important;
        padding-right: 3rem !important;
    }

    /* Sidebar Refinement */
    [data-testid="stSidebar"] {
        background-color: #ffffff !important;
        border-right: 1px solid #e2e8f0;
        padding: 2rem 1rem !important;
    }
    
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: #0f172a !important;
        margin-bottom: 1rem;
    }

    /* Header Section */
    h1 {
        font-weight: 700 !important;
        color: #0f172a !important;
        margin-bottom: 0.5rem !important;
    }

    h2, h3 {
        color: #1e293b !important;
        font-weight: 600 !important;
        margin-top: 1.5rem !important;
        margin-bottom: 1rem !important;
    }

    /* Dataframe Premium Styling */
    .stDataFrame {
        border: 1px solid #e2e8f0 !important;
        border-radius: 12px !important;
        background-color: #ffffff;
    }

    /* Expander/Accordion Polish */
    .stExpander {
        background-color: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        border-radius: 10px !important;
        margin-bottom: 0.75rem !important;
        padding: 0.5rem !important;
    }

    /* Metrics and Status Cards */
    div.stAlert {
        border-radius: 8px !important;
        padding: 1rem !important;
    }
    
    /* Scrollbar Styling */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: #f1f5f9; }
    ::-webkit-scrollbar-thumb { background: #cbd5e1; border-radius: 10px; }
    ::-webkit-scrollbar-thumb:hover { background: #94a3b8; }
    </style>
""", unsafe_allow_html=True)

# File Paths
ENRICHED_PATH = "data/enriched_transactions.jsonl"
AGENT_PATH = "data/agent_context.jsonl"

def load_jsonl_optimized(path, limit=500):
    if not os.path.exists(path): return pd.DataFrame()
    data = []
    try:
        with open(path, "r") as f:
            lines = f.readlines()
            for line in lines[-limit:]:
                data.append(json.loads(line))
    except Exception: return pd.DataFrame()
    return pd.DataFrame(data)

# Sidebar: System Information & Controls
with st.sidebar:
    st.image("https://raw.githubusercontent.com/FortAwesome/Font-Awesome/6.x/svgs/solid/shield-halved.svg", width=50)
    st.title("Vigil360")
    st.markdown("---")
    
    st.markdown("### Operational Nodes")
    st.success("🛰️ Simulator: ACTIVE")
    st.success("🧠 Risk Engine: ONLINE")
    st.warning("🤖 Agents: POLLING")
    
    st.markdown("---")
    st.markdown("### Compliance Context")
    st.write("**Region:** Global")
    st.write("**Latency:** < 450ms (P95)")
    st.write("**Data Stream:** Active")

# Header Section
st.title("Financial Crime Intelligence Dashboard")
st.markdown("*Research-Grade Streaming Compliance & Multi-Modal Risk Fusion*")
st.markdown("---")

# Primary Layout: 2/3 Main View | 1/3 Side Panels
col_main, col_panel = st.columns([2.2, 1])

# Load data - disabled cache for now to solve 'Unrecognized data set' error
df_enriched = load_jsonl_optimized(ENRICHED_PATH)
df_agent = load_jsonl_optimized(AGENT_PATH)

with col_main:
    st.subheader("📡 Transaction Backbone (Real-Time)")
    
    if not df_enriched.empty:
        # Polish Display Dataframe
        display_df = df_enriched.tail(12)[["timestamp", "nameOrig", "amount", "risk_score"]]
        display_df.columns = ["Event Time", "Entity ID", "Amount ($)", "Risk Score"]
        
        # High-Contrast Light Mode Highlighting
        def highlight_risk(row):
            background = '#fef2f2' if row['Risk Score'] > 0.4 else 'transparent'
            t_color = '#991b1b' if row['Risk Score'] > 0.4 else '#1e293b'
            font = 'bold' if row['Risk Score'] > 0.4 else 'normal'
            return [f'background-color: {background}; color: {t_color}; font-weight: {font}'] * len(row)

        st.dataframe(
            display_df.style.apply(highlight_risk, axis=1), 
            use_container_width=True, 
            height=450
        )
        
        # Risk Score Variance (Premium Altair Chart)
        # Solving 'Unrecognized data set' issue by avoiding complex gradients + combined layers in high-freq updates
        st.subheader("Temporal Risk Variance (Sub-Second)")
        chart_data = df_enriched.tail(100).copy()
        chart_data = chart_data.reset_index(drop=True).reset_index()
        chart_data.columns = ['transaction_idx', 'timestamp', 'nameOrig', 'type', 'amount', 'oldBalanceOrig', 'newBalanceOrig', 'nameDest', 'oldBalanceDest', 'newBalanceDest', 'isFraud', 'isFlaggedFraud', 'risk_score', 'confidence', 'is_alert']
        
        # Simple, robust Altair definition
        chart = alt.Chart(chart_data).mark_area(
            line={'color': '#2563eb'},
            color=alt.Gradient(
                gradient='linear',
                stops=[alt.GradientStop(color='#ffffff', offset=0),
                       alt.GradientStop(color='#2563eb', offset=1)],
                x1=1, x2=1, y1=1, y2=0
            ),
            opacity=0.3
        ).encode(
            x=alt.X('transaction_idx:Q', title='Transaction Sequence', axis=alt.Axis(labels=False)),
            y=alt.Y('risk_score:Q', title='Risk Score', scale=alt.Scale(domain=[0, 1.0])),
            tooltip=['transaction_idx', 'risk_score']
        ).properties(height=300)
        
        st.altair_chart(chart, use_container_width=True)
    else:
        st.info("Searching for Streaming Backbone Data...")

with col_panel:
    st.subheader("🚨 Threat Panel")
    
    # Alert Aggregation
    df_alerts = df_enriched[df_enriched["is_alert"] == True] if not df_enriched.empty else pd.DataFrame()
    
    if not df_alerts.empty:
        st.error(f"ATTENTION: {len(df_alerts)} Critical Risk Alerts")
        
        # Agent Reasoning Sections
        if not df_agent.empty:
            st.markdown("#### 🕵️ Investigation Roots")
            for _, row in df_agent.tail(5).iterrows():
                with st.expander(f"Entity: {row['entity_id']}", expanded=False):
                    st.write(f"**Sanctions (OFAC):** {row['sanctions']}")
                    st.write(f"**Adverse Media (GDELT):** {row['adverse_media']}")
                    st.progress(row['agent_confidence'], text=f"Recall Confidence: {int(row['agent_confidence']*100)}%")
        else:
            st.info("Agents are presently traversing Adverse Media graphs...")
    else:
        st.success("Network Status: NORMAL")

# Auto-refresh loop
time.sleep(1.5) # Slight increase in sleep to allow browser to keep up
st.rerun()
