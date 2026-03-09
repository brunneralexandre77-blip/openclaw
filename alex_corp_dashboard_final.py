import streamlit as st
import json
import subprocess
from datetime import datetime
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Alex Corp Command Center", page_icon="🚀", layout="wide", initial_sidebar_state="collapsed")

# Custom CSS
st.markdown("""
<style>
    * { font-family: 'Inter', sans-serif; }
    .main { background: #0f172a; color: #e2e8f0; }
    .org-card {
        background: linear-gradient(135deg, #334155 0%, #1e293b 100%);
        border: 2px solid #475569;
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s;
    }
    .org-card:hover {
        border-color: #3b82f6;
        transform: translateY(-4px);
    }
    .org-card.active {
        border-color: #3b82f6;
        box-shadow: 0 0 0 4px rgba(59,130,246,0.2);
    }
    .config-panel {
        background: #1e293b;
        border-radius: 16px;
        padding: 24px;
        border: 1px solid #334155;
    }
    .tag {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 4px;
    }
    .tag-skill { background: rgba(59,130,246,0.2); color: #60a5fa; }
    .tag-tool { background: rgba(16,185,129,0.2); color: #34d399; }
</style>
""", unsafe_allow_html=True)

# Data
AGENTS = {
    'alex': {'name': 'Alex', 'role': 'CEO', 'avatar': '👤', 'status': 'online', 'type': 'human',
             'prompt': 'CEO of Alex Corp', 'model': 'human', 'skills': ['Leadership'], 'tools': ['Dashboard']},
    'milfred': {'name': 'Milfred', 'role': 'Chief of Staff', 'avatar': '🔹', 'status': 'online', 'type': 'agent',
                'prompt': 'Coordinate departments', 'model': 'moonshot/kimi-k2.5', 'skills': ['Coordination'], 'tools': ['OpenClaw']},
    'trading_bot': {'name': 'Trading Bot', 'role': 'Futures Trader', 'avatar': '🤖', 'status': 'online', 'type': 'agent',
                    'prompt': 'Trading bot', 'model': 'moonshot/kimi-k2.5', 'skills': ['Trading'], 'tools': ['Binance']},
    'security': {'name': 'Security', 'role': 'Security Agent', 'avatar': '🔒', 'status': 'running', 'type': 'agent',
                 'prompt': 'Monitor threats', 'model': 'ollama/llama3.1:8b', 'skills': ['Scanning'], 'tools': ['Security Tools']},
}

if 'selected' not in st.session_state:
    st.session_state.selected = None

# Header
st.markdown("<h1 style='text-align: center; color: #fff;'>🚀 ALEX CORP</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #64748b;'>AI Agent Command Center</p>", unsafe_allow_html=True)

# Layout
col1, col2 = st.columns([2, 1])

with col1:
    st.markdown("### 🏢 Organization Structure")
    
    # CEO
    agent = AGENTS['alex']
    selected = st.session_state.selected == 'alex'
    if st.button(f"{agent['avatar']} {agent['name']} - {agent['role']}", key="btn_alex", use_container_width=True):
        st.session_state.selected = 'alex'
        st.rerun()
    st.markdown(f"""
    <div class="org-card {'active' if selected else ''}">
        <div style="font-size: 2.5rem;">{agent['avatar']}</div>
        <div style="font-weight: 700; color: #fff;">{agent['name']}</div>
        <div style="color: #94a3b8;">{agent['role']}</div>
        <div style="color: #10b981; font-size: 0.8rem;">● {agent['status'].upper()}</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div style='text-align: center; color: #475569;'>⬇</div>", unsafe_allow_html=True)
    
    # Milfred
    agent = AGENTS['milfred']
    selected = st.session_state.selected == 'milfred'
    if st.button(f"{agent['avatar']} {agent['name']} - {agent['role']}", key="btn_milfred", use_container_width=True):
        st.session_state.selected = 'milfred'
        st.rerun()
    st.markdown(f"""
    <div class="org-card {'active' if selected else ''}">
        <div style="font-size: 2.5rem;">{agent['avatar']}</div>
        <div style="font-weight: 700; color: #fff;">{agent['name']}</div>
        <div style="color: #94a3b8;">{agent['role']}</div>
        <div style="color: #10b981; font-size: 0.8rem;">● {agent['status'].upper()}</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<div style='text-align: center; color: #475569;'>⬇</div>", unsafe_allow_html=True)
    
    # Agents row
    cols = st.columns(2)
    for i, (aid, agent) in enumerate([('trading_bot', AGENTS['trading_bot']), ('security', AGENTS['security'])]):
        with cols[i]:
            selected = st.session_state.selected == aid
            if st.button(f"{agent['name']}", key=f"btn_{aid}", use_container_width=True):
                st.session_state.selected = aid
                st.rerun()
            st.markdown(f"""
            <div class="org-card {'active' if selected else ''}">
                <div style="font-size: 2rem;">{agent['avatar']}</div>
                <div style="font-weight: 600; color: #fff;">{agent['name']}</div>
                <div style="color: #94a3b8; font-size: 0.9rem;">{agent['role']}</div>
                <div style="color: {'#10b981' if agent['status'] == 'online' else '#f59e0b'}; font-size: 0.75rem;">● {agent['status'].upper()}</div>
            </div>
            """, unsafe_allow_html=True)

with col2:
    st.markdown("### ⚙️ Configuration")
    
    if st.session_state.selected and st.session_state.selected in AGENTS:
        agent = AGENTS[st.session_state.selected]
        
        st.markdown(f"""
        <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 20px;">
            <div style="font-size: 2.5rem;">{agent['avatar']}</div>
            <div>
                <div style="font-weight: 700; color: #fff;">{agent['name']}</div>
                <div style="color: #94a3b8;">{agent['role']}</div>
            </div>
        </div>
        """)
        
        if agent['type'] == 'agent':
            # Prompt
            st.markdown("**📝 Prompt**")
            st.text_area("", value=agent['prompt'], height=100, key="prompt")
            
            # Model
            st.markdown("**🤖 Model**")
            model = st.selectbox("", ['moonshot/kimi-k2.5', 'ollama/llama3.1:8b'], 
                               index=0 if 'kimi' in agent['model'] else 1)
            if 'ollama' in model:
                st.success("💰 $0 - Free")
            
            # Skills
            st.markdown("**🎯 Skills**")
            for skill in agent['skills']:
                st.markdown(f'<span class="tag tag-skill">{skill}</span>', unsafe_allow_html=True)
            st.text_input("Add skill", key="skill")
            
            # Tools
            st.markdown("**🔧 Tools**")
            for tool in agent['tools']:
                st.markdown(f'<span class="tag tag-tool">{tool}</span>', unsafe_allow_html=True)
            st.text_input("Add tool", key="tool")
            
            # Status
            st.markdown("**📊 Status**")
            st.selectbox("", ['online', 'offline', 'pending'], 
                        index=['online', 'offline', 'pending'].index(agent['status']))
            
            if st.button("💾 Save", type="primary", use_container_width=True):
                st.success("Saved!")
        else:
            st.info("Human role - no AI config")
    else:
        st.markdown("""
        <div style="text-align: center; color: #64748b; padding: 40px;">
            <div style="font-size: 3rem; margin-bottom: 16px;">👆</div>
            <div>Select an agent to configure</div>
        </div>
        """)
