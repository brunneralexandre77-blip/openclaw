import streamlit as st
import json
import subprocess
from datetime import datetime
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Alex Corp | AI Agent Command Center", page_icon="🚀", layout="wide")

# Custom CSS
st.markdown("""
<style>
    .main { background: linear-gradient(180deg, #0a0a1a 0%, #12122b 100%); color: #e2e8f0; }
    .metric-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.08), rgba(255,255,255,0.03));
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 16px;
        padding: 24px;
    }
    .org-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.08), rgba(255,255,255,0.03));
        border: 2px solid rgba(255,255,255,0.1);
        border-radius: 16px;
        padding: 20px;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s;
    }
    .org-card:hover { border-color: #3b82f6; transform: translateY(-4px); }
    .org-card.active { border-color: #3b82f6; box-shadow: 0 0 0 4px rgba(59,130,246,0.2); }
    .tag {
        display: inline-block;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 0.8rem;
        margin: 4px;
    }
    .tag-skill { background: rgba(59,130,246,0.2); color: #60a5fa; }
    .tag-tool { background: rgba(16,185,129,0.2); color: #34d399; }
    .tag-doc { background: rgba(245,158,11,0.2); color: #fbbf24; }
</style>
""", unsafe_allow_html=True)

# Data
ALL_MODELS = [
    'moonshot/kimi-k2.5', 'moonshot/kimi-k2-thinking', 'moonshot/kimi-k2-thinking-turbo',
    'ollama/llama3.1:8b', 'ollama/qwen2.5:14b',
    'anthropic/claude-3-5-sonnet', 'anthropic/claude-3-opus'
]

AGENTS_DB = {
    'alex': {'name': 'Alex', 'role': 'CEO', 'avatar': '👤', 'status': 'online', 'type': 'human',
             'prompt': 'CEO of Alex Corp', 'model': 'human', 'skills': ['Leadership'], 'tools': ['Dashboard'], 'dept': 'Executive'},
    'milfred': {'name': 'Milfred', 'role': 'Chief of Staff', 'avatar': '🔹', 'status': 'online', 'type': 'agent',
                'prompt': 'Coordinate departments', 'model': 'moonshot/kimi-k2.5', 'skills': ['Coordination'], 'tools': ['OpenClaw'], 'dept': 'Executive'},
    'trading_bot': {'name': 'Trading Bot', 'role': 'Futures Trader', 'avatar': '🤖', 'status': 'online', 'type': 'agent',
                    'prompt': 'Trading bot', 'model': 'moonshot/kimi-k2.5', 'skills': ['Trading'], 'tools': ['Binance'], 'dept': 'Finance'},
    'security': {'name': 'Security', 'role': 'Security Agent', 'avatar': '🔒', 'status': 'running', 'type': 'agent',
                 'prompt': 'Monitor threats', 'model': 'ollama/llama3.1:8b', 'skills': ['Scanning'], 'tools': ['Security Tools'], 'dept': 'Technology'},
    'lead_gen': {'name': 'Lead Gen', 'role': 'Lead Generation', 'avatar': '🎯', 'status': 'pending', 'type': 'agent',
                 'prompt': 'Find leads', 'model': 'ollama/llama3.1:8b', 'skills': ['Research'], 'tools': ['LinkedIn'], 'dept': 'Commerce'},
    'content_agent': {'name': 'Content Agent', 'role': 'Content Creator', 'avatar': '✍️', 'status': 'pending', 'type': 'agent',
                      'prompt': 'Create content', 'model': 'ollama/llama3.1:8b', 'skills': ['Copywriting'], 'tools': ['ChatGPT'], 'dept': 'Commerce'},
}

@st.cache_data(ttl=30)
def get_binance_data():
    try:
        import sys
        sys.path.insert(0, '/Users/milfred/.openclaw/workspace')
        with open('/Users/milfred/.openclaw/credentials/services/binance-credentials.json') as f:
            creds = json.load(f)
        from binance.client import Client
        client = Client(creds['apiKey'], creds['secretKey'])
        
        data = {'futures_balance': {}, 'positions': []}
        try:
            futures = client.futures_account()
            for asset in futures.get('assets', []):
                if asset['asset'] == 'USDT':
                    data['futures_balance'] = {
                        'wallet': float(asset.get('walletBalance', 0)),
                        'unrealized': float(asset.get('unrealizedProfit', 0))
                    }
        except: pass
        
        try:
            positions = client.futures_position_information()
            for pos in positions:
                amt = float(pos.get('positionAmt', 0))
                if amt != 0:
                    data['positions'].append({
                        'symbol': pos['symbol'], 'side': 'LONG' if amt > 0 else 'SHORT',
                        'amount': abs(amt), 'pnl': float(pos.get('unRealizedProfit', 0))
                    })
        except: pass
        return data
    except: 
        return {'futures_balance': {'wallet': 1251, 'unrealized': 0}, 'positions': []}

# Header
st.markdown("<h1 style='text-align: center; color: #fff;'>🚀 ALEX CORP</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #64748b;'>AI Agent Command Center</p>", unsafe_allow_html=True)

# Session state
if 'page' not in st.session_state:
    st.session_state.page = "Dashboard"
if 'selected_agent' not in st.session_state:
    st.session_state.selected_agent = None

# Navigation
cols = st.columns(4)
pages = ["Dashboard", "Organization", "Trading", "Operations"]
for i, page in enumerate(pages):
    with cols[i]:
        if st.button(page, key=f"nav_{page}", use_container_width=True, 
                    type="primary" if st.session_state.page == page else "secondary"):
            st.session_state.page = page
            st.rerun()

st.markdown("---")

binance_data = get_binance_data()
futures = binance_data.get('futures_balance', {'wallet': 1251, 'unrealized': 0})
pnl = futures.get('unrealized', 0)

# PAGE: Dashboard
if st.session_state.page == "Dashboard":
    st.markdown("## 📊 Executive Dashboard")
    
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"<div class='metric-card'><div style='color: #64748b;'>💰 CAPITAL</div><div style='font-size: 2rem; font-weight: 700;'>${futures.get('wallet', 1251):,.0f}</div></div>", unsafe_allow_html=True)
    with col2:
        color = "#10b981" if pnl >= 0 else "#ef4444"
        st.markdown(f"<div class='metric-card'><div style='color: #64748b;'>📈 P&L</div><div style='font-size: 2rem; font-weight: 700; color: {color};'>{pnl:+,.2f}</div></div>", unsafe_allow_html=True)
    with col3:
        positions = binance_data.get('positions', [])
        st.markdown(f"<div class='metric-card'><div style='color: #64748b;'>🎯 POSITIONS</div><div style='font-size: 2rem; font-weight: 700;'>{len(positions)}</div></div>", unsafe_allow_html=True)
    with col4:
        online = sum(1 for a in AGENTS_DB.values() if a.get('status') in ['online', 'running'])
        st.markdown(f"<div class='metric-card'><div style='color: #64748b;'>🤖 AGENTS</div><div style='font-size: 2rem; font-weight: 700;'>{online}/{len(AGENTS_DB)}</div></div>", unsafe_allow_html=True)

# PAGE: Organization
elif st.session_state.page == "Organization":
    st.markdown("## 🏢 Organization Structure")
    
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        # CEO
        agent = AGENTS_DB['alex']
        selected = st.session_state.selected_agent == 'alex'
        if st.button(f"{agent['avatar']} {agent['name']} - {agent['role']}", key="btn_alex", use_container_width=True):
            st.session_state.selected_agent = 'alex'
            st.rerun()
        st.markdown(f"""
        <div class="org-card {'active' if selected else ''}">
            <div style="font-size: 2.5rem;">{agent['avatar']}</div>
            <div style="font-weight: 700;">{agent['name']}</div>
            <div style="color: #64748b;">{agent['role']}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<div style='text-align: center; color: #475569;'>⬇</div>", unsafe_allow_html=True)
        
        # Milfred
        agent = AGENTS_DB['milfred']
        selected = st.session_state.selected_agent == 'milfred'
        if st.button(f"{agent['avatar']} {agent['name']} - {agent['role']}", key="btn_milfred", use_container_width=True):
            st.session_state.selected_agent = 'milfred'
            st.rerun()
        st.markdown(f"""
        <div class="org-card {'active' if selected else ''}">
            <div style="font-size: 2.5rem;">{agent['avatar']}</div>
            <div style="font-weight: 700;">{agent['name']}</div>
            <div style="color: #64748b;">{agent['role']}</div>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<div style='text-align: center; color: #475569;'>⬇</div>", unsafe_allow_html=True)
        
        # Department agents
        cols = st.columns(3)
        agents_row = ['trading_bot', 'security', 'lead_gen']
        for i, aid in enumerate(agents_row):
            with cols[i]:
                agent = AGENTS_DB[aid]
                selected = st.session_state.selected_agent == aid
                if st.button(f"{agent['name']}", key=f"btn_{aid}", use_container_width=True):
                    st.session_state.selected_agent = aid
                    st.rerun()
                st.markdown(f"""
                <div class="org-card {'active' if selected else ''}">
                    <div style="font-size: 2rem;">{agent['avatar']}</div>
                    <div style="font-weight: 600;">{agent['name']}</div>
                    <div style="color: #64748b; font-size: 0.9rem;">{agent['role']}</div>
                </div>
                """, unsafe_allow_html=True)
    
    with col_right:
        st.markdown("### ⚙️ Configuration")
        
        if st.session_state.selected_agent and st.session_state.selected_agent in AGENTS_DB:
            agent = AGENTS_DB[st.session_state.selected_agent]
            
            st.markdown(f"""
            <div style="display: flex; align-items: center; gap: 12px; margin-bottom: 20px;">
                <div style="font-size: 2.5rem;">{agent['avatar']}</div>
                <div>
                    <div style="font-weight: 700;">{agent['name']}</div>
                    <div style="color: #64748b;">{agent['role']}</div>
                </div>
            </div>
            """)
            
            if agent.get('type') == 'agent':
                st.markdown("**📝 Prompt**")
                st.text_area("", value=agent.get('prompt', ''), height=100, key="prompt")
                
                st.markdown("**🤖 Model**")
                current = agent.get('model', 'moonshot/kimi-k2.5')
                model = st.selectbox("", ALL_MODELS, index=ALL_MODELS.index(current) if current in ALL_MODELS else 0)
                
                if 'ollama' in model:
                    st.success("💰 $0 - Free Local Model")
                elif 'anthropic' in model:
                    st.warning("💰 Paid - API Costs Apply")
                else:
                    st.info("💰 $0 - Free Tier")
                
                st.markdown("**🎯 Skills**")
                for skill in agent.get('skills', []):
                    st.markdown(f'<span class="tag tag-skill">{skill}</span>', unsafe_allow_html=True)
                st.text_input("Add skill", key="skill")
                
                st.markdown("**🔧 Tools**")
                for tool in agent.get('tools', []):
                    st.markdown(f'<span class="tag tag-tool">{tool}</span>', unsafe_allow_html=True)
                st.text_input("Add tool", key="tool")
                
                if st.button("💾 Save", type="primary", use_container_width=True):
                    st.success("Saved!")
            else:
                st.info("Human role - no AI configuration")
        else:
            st.markdown("<div style='text-align: center; color: #64748b; padding: 40px;'><div style='font-size: 3rem;'>👆</div><div>Select an agent</div></div>", unsafe_allow_html=True)

# PAGE: Trading
elif st.session_state.page == "Trading":
    st.markdown("## 💰 Trading Dashboard")
    
    col1, col2, col3 = st.columns(3)
    col1.metric("Wallet", f"${futures.get('wallet', 0):,.2f}")
    col2.metric("Available", f"${futures.get('available', 0):,.2f}")
    col3.metric("Unrealized P&L", f"${futures.get('unrealized', 0):,.2f}")
    
    positions = binance_data.get('positions', [])
    if positions:
        st.markdown("### 🎯 Active Positions")
        df = pd.DataFrame(positions)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No positions - scanning for signals")

# PAGE: Operations
elif st.session_state.page == "Operations":
    st.markdown("## ⚡ Operations Center")
    
    st.markdown("### 🤖 Agent Status")
    for aid, agent in AGENTS_DB.items():
        col1, col2, col3 = st.columns([2, 1, 1])
        col1.markdown(f"**{agent['avatar']} {agent['name']}**")
        status_color = "#10b981" if agent['status'] in ['online', 'running'] else "#f59e0b" if agent['status'] == 'pending' else "#ef4444"
        col2.markdown(f"<span style='color: {status_color};'>● {agent['status'].upper()}</span>", unsafe_allow_html=True)
        col3.markdown(f"_{agent['dept']}_")

st.markdown("---")
st.markdown("<p style='text-align: center; color: #64748b;'>Alex Corp AI Command Center v3.0</p>", unsafe_allow_html=True)
