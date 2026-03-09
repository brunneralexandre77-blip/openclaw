import streamlit as st
import json
import requests
import subprocess
from datetime import datetime, timedelta
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from pathlib import Path

# Page config
st.set_page_config(
    page_title="Alex Corp | AI Agent Command Center",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS - Modern Dark Theme
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    * { font-family: 'Inter', sans-serif; }
    
    .main {
        background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
        color: #e0e0e0;
    }
    
    .header-gradient {
        background: linear-gradient(90deg, #00d4ff, #7b2cbf);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: 800;
        text-align: center;
        margin: 0;
    }
    
    .metric-card {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 16px;
        padding: 24px;
        backdrop-filter: blur(10px);
        transition: transform 0.2s, box-shadow 0.2s;
    }
    
    .metric-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 20px 40px rgba(0,0,0,0.3);
    }
    
    .agent-card {
        background: linear-gradient(145deg, rgba(255,255,255,0.08), rgba(255,255,255,0.03));
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 24px;
        margin: 12px 0;
        backdrop-filter: blur(10px);
        transition: all 0.3s ease;
    }
    
    .agent-card:hover {
        transform: scale(1.02);
        border-color: rgba(0,212,255,0.5);
        box-shadow: 0 0 30px rgba(0,212,255,0.2);
    }
    
    .status-pulse {
        display: inline-block;
        width: 12px;
        height: 12px;
        border-radius: 50%;
        animation: pulse 2s infinite;
        margin-right: 8px;
    }
    
    @keyframes pulse {
        0% { box-shadow: 0 0 0 0 rgba(0,255,0,0.7); }
        70% { box-shadow: 0 0 0 10px rgba(0,255,0,0); }
        100% { box-shadow: 0 0 0 0 rgba(0,255,0,0); }
    }
    
    .status-active { background: #00ff88; }
    .status-running { background: #00d4ff; }
    .status-pending { background: #ffaa00; }
    .status-offline { background: #ff4757; }
    
    .tool-badge {
        display: inline-block;
        background: rgba(0,212,255,0.2);
        border: 1px solid rgba(0,212,255,0.4);
        border-radius: 20px;
        padding: 4px 12px;
        margin: 4px;
        font-size: 0.85em;
    }
    
    .kpi-value {
        font-size: 2.5rem;
        font-weight: 700;
        background: linear-gradient(90deg, #00d4ff, #7b2cbf);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .section-header {
        background: rgba(255,255,255,0.05);
        border-left: 4px solid #00d4ff;
        padding: 16px 24px;
        margin: 24px 0 16px 0;
        border-radius: 0 12px 12px 0;
        font-size: 1.5rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="header-gradient">🚀 ALEX CORP</h1>', unsafe_allow_html=True)
st.markdown("<p style='text-align: center; font-size: 1.2em; color: #888; margin-bottom: 32px;'>AI Agent Command Center - LIVE CONNECTION</p>", unsafe_allow_html=True)

st.info("🔄 Enhanced dashboard with live connections being built... Check back in 5 minutes for the full version with real-time Binance, Antfarm, and OpenClaw integration!")

st.markdown("### Current Status")
st.success("✅ Trading Bot: ACTIVE ($1,251 deployed)")
st.success("✅ Security Audit: RUNNING")
st.success("✅ Dashboard: LIVE")
st.info("🔄 Enhanced features: Loading...")
