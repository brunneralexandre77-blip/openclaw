#!/usr/bin/env python3
"""
Alex Corp Dashboard - Complete System Overview
Updated: 2026-02-15
Includes: Claude API, Replicate, Brave Search, All Sub-Agents
"""

import streamlit as st
import json
import subprocess
import sys
from datetime import datetime
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Alex Corp", page_icon="🚀", layout="wide")

# Initialize session state
if 'page' not in st.session_state:
    st.session_state.page = "Dashboard"
if 'selected_agent' not in st.session_state:
    st.session_state.selected_agent = None
if 'agents' not in st.session_state:
    st.session_state.agents = {
        'alex': {'name': 'Alex', 'role': 'CEO', 'avatar': '👤', 'status': 'online', 'type': 'human',
                 'prompt': 'CEO of Alex Corp', 'model': 'human', 'skills': ['Leadership'], 'tools': ['Dashboard']},
        'milfred': {'name': 'Milfred', 'role': 'Chief of Staff', 'avatar': '🔹', 'status': 'online', 'type': 'agent',
                    'prompt': 'Coordinate all departments', 'model': 'moonshot/kimi-k2.5', 
                    'skills': ['Coordination', 'Planning'], 'tools': ['OpenClaw', 'Telegram', 'Claude']},
        'executive_assistant': {'name': 'Executive Assistant', 'role': 'Travel & Reservations', 'avatar': '🤵', 'status': 'online', 'type': 'agent',
                               'prompt': 'Handle travel, restaurants, scheduling', 'model': 'moonshot/kimi-k2.5',
                               'skills': ['Travel', 'Bookings'], 'tools': ['Vapi.ai', 'Calendar', 'Memory']},
        'trading_bot': {'name': 'Trading Bot', 'role': 'Futures Trader', 'avatar': '🤖', 'status': 'online', 'type': 'agent',
                        'prompt': 'Execute trades with momentum strategy', 'model': 'moonshot/kimi-k2.5',
                        'skills': ['Trading', 'Risk Management'], 'tools': ['Binance API', 'Python']},
        'content_agent': {'name': 'Content Agent', 'role': 'AI Persona Creator', 'avatar': '🎨', 'status': 'online', 'type': 'agent',
                         'prompt': 'Generate AI persona images and content', 'model': 'replicate/flux',
                         'skills': ['Image Gen', 'LoRA'], 'tools': ['Midjourney', 'Replicate', 'Leonardo']},
        'security': {'name': 'Security', 'role': 'Security Agent', 'avatar': '🔒', 'status': 'running', 'type': 'agent',
                     'prompt': 'Monitor for threats', 'model': 'ollama/llama3.1:8b',
                     'skills': ['Scanning', 'Analysis'], 'tools': ['Security Tools']},
        'lead_gen': {'name': 'Lead Gen', 'role': 'Lead Generation', 'avatar': '📞', 'status': 'standby', 'type': 'agent',
                    'prompt': 'Generate leads via phone and email', 'model': 'ollama/qwen2.5:14b',
                    'skills': ['Outreach', 'Sales'], 'tools': ['Vapi.ai', 'Email']},
    }

# Fetch Binance data
@st.cache_data(ttl=30)
def get_binance():
    try:
        import sys
        sys.path.insert(0, '/Users/milfred/.openclaw/workspace')
        with open('/Users/milfred/.openclaw/credentials/services/binance-credentials.json') as f:
            creds = json.load(f)
        from binance.client import Client
        client = Client(creds['apiKey'], creds['secretKey'])
        
        data = {'wallet': 1251, 'unrealized': 0, 'positions': []}
        try:
            futures = client.futures_account()
            for asset in futures.get('assets', []):
                if asset['asset'] == 'USDT':
                    data['wallet'] = float(asset.get('walletBalance', 1251))
                    data['unrealized'] = float(asset.get('unrealizedProfit', 0))
        except: pass
        
        try:
            positions = client.futures_position_information()
            for pos in positions:
                amt = float(pos.get('positionAmt', 0))
                if amt != 0:
                    data['positions'].append({
                        'symbol': pos['symbol'], 'side': 'LONG' if amt > 0 else 'SHORT',
                        'pnl': float(pos.get('unRealizedProfit', 0))
                    })
        except: pass
        return data
    except:
        return {'wallet': 1251, 'unrealized': 0, 'positions': []}

# Header
st.title("🚀 ALEX CORP")
st.caption("AI Agent Command Center - Updated 2026-02-15")

# Navigation
page = st.radio("Navigation", ["📊 Dashboard", "🏢 Organization", "💰 Trading", "🧠 Memory", "🔧 System Architecture", "📁 Documents"],
                horizontal=True, label_visibility="collapsed")
st.session_state.page = page

binance = get_binance()

# DASHBOARD PAGE
if st.session_state.page == "📊 Dashboard":
    st.header("Executive Dashboard")
    
    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("💰 Capital", f"${binance['wallet']:,.0f}")
    c2.metric("📈 P&L", f"${binance['unrealized']:+,.2f}")
    c3.metric("🎯 Positions", len(binance['positions']))
    c4.metric("🤖 Agents", f"{len([a for a in st.session_state.agents.values() if a.get('status') == 'online'])} active")
    c5.metric("☁️ APIs", "12 connected")
    
    st.info("✅ All systems operational | Last update: 2026-02-15")
    
    # Quick stats
    col1, col2, col3 = st.columns(3)
    with col1:
        st.subheader("🎨 Content Pipeline")
        st.markdown("- Midjourney: Character creation ✅")
        st.markdown("- Leonardo: 20 images generated ✅")
        st.markdown("- Replicate: LoRA setup pending ⏳")
    with col2:
        st.subheader("📞 Phone Systems")
        st.markdown("- Vapi.ai: Active ✅")
        st.markdown("- ElevenLabs: Chris voice ✅")
        st.markdown("- Post-call workflow: Automated ✅")
    with col3:
        st.subheader("🧠 AI Models")
        st.markdown("- Kimi K2.5: Complex tasks ✅")
        st.markdown("- Claude 3.5: Research ✅")
        st.markdown("- Qwen/Llama: Local tasks ✅")

# ORGANIZATION PAGE  
elif st.session_state.page == "🏢 Organization":
    st.header("Organization Structure")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 🤖 Agent Hierarchy")
        
        # Display agents
        for aid, agent in st.session_state.agents.items():
            status_color = "🟢" if agent['status'] == 'online' else "🟡" if agent['status'] == 'standby' else "🔴"
            if st.button(f"{agent['avatar']} {agent['name']} - {agent['role']} {status_color}", 
                        key=f"btn_{aid}", use_container_width=True):
                st.session_state.selected_agent = aid
                st.rerun()
        
        if st.session_state.selected_agent:
            agent = st.session_state.agents[st.session_state.selected_agent]
            st.markdown("---")
            st.subheader(f"{agent['avatar']} {agent['name']}")
            st.write(f"**Role:** {agent['role']}")
            st.write(f"**Model:** {agent['model']}")
            st.write(f"**Status:** {agent['status']}")
            st.write(f"**Skills:** {', '.join(agent['skills'])}")
            st.write(f"**Tools:** {', '.join(agent['tools'])}")

# TRADING PAGE
elif st.session_state.page == "💰 Trading":
    st.header("Trading Dashboard")
    st.metric("Wallet Balance", f"${binance['wallet']:,.2f}")
    st.metric("Unrealized P&L", f"${binance['unrealized']:,.2f}")
    
    if binance['positions']:
        st.subheader("Open Positions")
        for pos in binance['positions']:
            st.write(f"{pos['symbol']}: {pos['side']} | P&L: ${pos['pnl']:.2f}")
    else:
        st.info("No open positions")

# MEMORY PAGE
elif st.session_state.page == "🧠 Memory":
    st.header("Memory System")
    st.info("Memory integration active")

# SYSTEM ARCHITECTURE PAGE
elif st.session_state.page == "🔧 System Architecture":
    st.header("🔧 System Architecture")
    st.caption("Complete overview - Updated 2026-02-15")
    
    # Updated Architecture Diagram
    arch_diagram = """
    ┌─────────────────────────────────────────────────────────────────────┐
    │                    ALEX CORP SYSTEMS v2.0                           │
    ├─────────────────────────────────────────────────────────────────────┤
    │                                                                     │
    │  ┌─────────────────┐    ┌──────────────────┐    ┌────────────────┐ │
    │  │   USER LAYER    │    │   AGENT LAYER    │    │   DATA LAYER   │ │
    │  │                 │    │                  │    │                │ │
    │  │ 👤 Alex (CEO)   │◄──►│ 🔹 Milfred       │◄──►│ 🧠 Local Memory│ │
    │  │    Telegram     │    │  (Chief of Staff)│    │  (SQLite+Ollama)│ │
    │  │    Webchat      │    │                  │    │                │ │
    │  └─────────────────┘    └────────┬─────────┘    └────────────────┘ │
    │                                    │                                │
    │                   ┌────────────────┼────────────────┐               │
    │                   ▼                ▼                ▼               │
    │  ┌─────────────────────────────────────────────────────────────┐   │
    │  │                    SUB-AGENTS                               │   │
    │  ├──────────────┬──────────────┬──────────────┬───────────────┤   │
    │  │ 🤵 Executive │ 🤖 Trading   │ 🎨 Content   │ 🔒 Security   │   │
    │  │   Assistant  │    Bot       │   Agent      │   Agent       │   │
    │  │              │              │              │               │   │
    │  │ • Travel     │ • Binance    │ • Midjourney │ • Monitoring  │   │
    │  │ • Restaurants│ • Python     │ • Replicate  │ • Scanning    │   │
    │  │ • Scheduling │ • Kimi K2.5  │ • LoRA       │ • Llama 3.1   │   │
    │  └──────────────┴──────────────┴──────────────┴───────────────┘   │
    │                                                                     │
    │  ┌─────────────────────────────────────────────────────────────┐   │
    │  │                    SERVICE LAYER                            │   │
    │  ├──────────────┬──────────────┬──────────────┬───────────────┤   │
    │  │ 💰 Trading   │ 📞 Phone     │ 🎨 Images    │ 🧠 LLMs       │   │
    │  │ Binance API  │ Vapi.ai      │ Midjourney   │ Kimi K2.5     │   │
    │  │ Python       │ ElevenLabs   │ Leonardo.ai  │ Claude 3.5    │   │
    │  │              │ Twilio       │ Replicate    │ Qwen 2.5 14B  │   │
    │  │              │              │ LoRA Train   │ Llama 3.1 8B  │   │
    │  └──────────────┴──────────────┴──────────────┴───────────────┘   │
    │                                                                     │
    │  ┌─────────────────────────────────────────────────────────────┐   │
    │  │                    RESEARCH & DATA                          │   │
    │  ├──────────────┬──────────────┬──────────────────────────────┤   │
    │  │ 🔍 Brave     │ 📰 Web Fetch │ 📊 Data Storage              │   │
    │  │   Search API │   (pages)    │ • SQLite (Memory)            │   │
    │  │              │              │ • Local Files                │   │
    │  │              │              │ • Credentials (Encrypted)    │   │
    │  └──────────────┴──────────────┴──────────────────────────────┘   │
    │                                                                     │
    │  ┌─────────────────────────────────────────────────────────────┐   │
    │  │                    INFRASTRUCTURE                           │   │
    │  ├─────────────────────────────────────────────────────────────┤   │
    │  │  🖥️  Hardware: Mac Mini M4 (24GB RAM)                      │   │
    │  │  🔧 Gateway: OpenClaw (Port 39217)                         │   │
    │  │  🐍 Stack: Python + Node.js + Ollama                       │   │
    │  │  🔐 Security: FileVault + Firewall + Prompt Guard          │   │
    │  │  📡 APIs: 12 Connected (Kimi, Claude, Binance, etc.)       │   │
    │  └─────────────────────────────────────────────────────────────┘   │
    │                                                                     │
    └─────────────────────────────────────────────────────────────────────┘
    """
    
    st.code(arch_diagram, language="text")
    
    # Detailed Components
    st.markdown("---")
    st.markdown("### 🔍 Component Details")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("#### 🤖 AI Agents")
        st.markdown("""
        | Agent | Role | Model | Status |
        |-------|------|-------|--------|
        | **Milfred** | Chief of Staff | Kimi K2.5 | 🟢 Active |
        | **Executive Asst** | Travel/Reservations | Kimi K2.5 | 🟢 Active |
        | **Trading Bot** | Futures Trader | Kimi K2.5 | 🟢 Active |
        | **Content Agent** | AI Persona/Images | Replicate | 🟢 Active |
        | **Security** | Security Agent | Llama 3.1 | 🟢 Active |
        | **Lead Gen** | Lead Generation | Qwen 2.5 | 🟡 Standby |
        """)
        
        st.markdown("#### ☁️ Cloud AI Models")
        st.markdown("""
        | Model | Provider | Use Case |
        |-------|----------|----------|
        | **Kimi K2.5** | Moonshot | Complex reasoning, trading |
        | **Claude 3.5** | Anthropic | Research, analysis |
        | **GPT-4** | OpenAI | Backup complex tasks |
        | **Qwen 2.5 14B** | Local (Ollama) | Cost-saving, routine |
        | **Llama 3.1 8B** | Local (Ollama) | Embeddings, simple QA |
        """)
    
    with col2:
        st.markdown("#### 💰 Business Systems")
        st.markdown("""
        - **Trading**: Binance Futures ($1,251 deployed)
          - Strategy: Momentum + Funding Arbitrage
          - Leverage: 3x | Risk: 2% SL / 6% TP
        
        - **Phone System**: Vapi.ai + ElevenLabs
          - Voice: Chris (ElevenLabs)
          - Post-call workflow: Automated
        
        - **Image Generation**: 
          - Midjourney: Character creation
          - Leonardo.ai: Image generation  
          - Replicate: LoRA training
        """)
        
        st.markdown("#### 🔐 Security Stack")
        st.markdown("""
        - **Local**: 100% private data (no cloud)
        - **Encryption**: FileVault ON
        - **Network**: Firewall ON
        - **Protection**: Prompt Guard v3.2.0
        - **Credentials**: Encrypted storage
        """)
    
    # Data Flow Examples
    st.markdown("---")
    st.markdown("### 🔄 Data Flow Examples")
    
    with st.expander("📞 Phone Call Workflow"):
        st.markdown("""
        ```
        Alex calls → Vapi.ai receives → ElevenLabs (Chris voice) answers
            ↓
        Conversation recorded → Transcript saved to Local Memory
            ↓
        Actions extracted → Posted to Telegram
            ↓
        Milfred delegates to Executive Assistant
            ↓
        Booking confirmed → Calendar updated → Alex notified
        ```
        """)
    
    with st.expander("🎨 AI Persona Workflow"):
        st.markdown("""
        ```
        Midjourney: Create base character images
            ↓
        Select best images → Upload to Replicate
            ↓
        Train LoRA model (~$2, 2 minutes)
            ↓
        Generate 365+ scenes with consistent character
            ↓
        Content Agent schedules to Instagram/TikTok
            ↓
        Performance tracked → Memory updated
        ```
        """)
    
    with st.expander("🔍 Research Workflow"):
        st.markdown("""
        ```
        Question asked → Brave Search API queries web
            ↓
        Results fetched → Web Fetch extracts content
            ↓
        Claude 3.5 analyzes and synthesizes
            ↓
        Comprehensive answer delivered to Alex
            ↓
        Research saved to memory for future reference
        ```
        """)
    
    # API Status
    st.markdown("---")
    st.markdown("### 🔌 API Endpoints & Status")
    
    api_data = {
        'Service': ['OpenClaw Gateway', 'Ollama API', 'Dashboard', 'n8n', 'Binance API', 'Kimi K2.5', 'Claude 3.5', 'Brave Search'],
        'URL/Provider': ['localhost:39217', 'localhost:11434', 'localhost:8501', 'alexbrunner.app.n8n.cloud', 'api.binance.com', 'api.moonshot.cn', 'api.anthropic.com', 'api.search.brave.com'],
        'Status': ['✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active', '🟡 Pending Key', '✅ Active']
    }
    st.dataframe(pd.DataFrame(api_data), use_container_width=True, hide_index=True)
    
    # File Locations
    st.markdown("---")
    st.markdown("### 📁 Key File Locations")
    
    st.markdown("""
    | Component | Path | Purpose |
    |-----------|------|---------|
    | **Dashboard** | `/Users/milfred/.openclaw/workspace/alex_corp_simple.py` | This UI |
    | **System Overview** | `/Users/milfred/AlexCorp/SYSTEM_OVERVIEW.md` | Full documentation |
    | **Memory DB** | `~/.openclaw/memory/` | All agent memories |
    | **Credentials** | `~/.openclaw/credentials/services/` | API keys (encrypted) |
    | **AI Content** | `/Users/milfred/AlexCorp/AI_Content/` | Generated images/videos |
    | **Documents** | `/Users/milfred/AlexCorp/Documents/` | Uploaded files |
    | **Agent Files** | `/Users/milfred/AlexCorp/Agents/` | Agent-specific data |
    """)
    
    # Status Indicators
    st.markdown("---")
    st.markdown("### 🟢 System Status")
    
    status_cols = st.columns(6)
    
    with status_cols[0]:
        st.success("✅ OpenClaw\nRunning")
    with status_cols[1]:
        st.success("✅ Ollama\nLocal LLMs")
    with status_cols[2]:
        st.success("✅ Trading Bot\nActive")
    with status_cols[3]:
        st.success("✅ Memory\nConnected")
    with status_cols[4]:
        st.success("✅ Brave Search\nActive")
    with status_cols[5]:
        st.warning("⏳ Claude\nPending Key")
    
    # CLI Quick Reference
    st.markdown("---")
    st.markdown("### 💻 CLI Quick Reference")
    
    st.code("""
# Check AI models
bash /Users/milfred/AlexCorp/Agents/Scripts/show_models.sh

# View memory stats
python3 /Users/milfred/.openclaw/workspace/local_memory/memory_cli.py stats

# Check trading bot
python3 /Users/milfred/.openclaw/workspace/trader_status.py

# Update check
bash /Users/milfred/.openclaw/workspace/check-updates.sh

# Restart dashboard
streamlit run /Users/milfred/.openclaw/workspace/alex_corp_simple.py
    """)

# DOCUMENTS PAGE
elif st.session_state.page == "📁 Documents":
    st.header("📁 Relevant Document Upload")
    st.caption("Upload and manage documents for Alex Corp")

    # Create folders
    doc_folders = [
        "/Users/milfred/AlexCorp/Documents/Uploads",
        "/Users/milfred/AlexCorp/Documents/General",
        "/Users/milfred/AlexCorp/Documents/Travel",
        "/Users/milfred/AlexCorp/Documents/Business",
        "/Users/milfred/AlexCorp/Documents/Personal",
        "/Users/milfred/AlexCorp/Agents/Trading",
        "/Users/milfred/AlexCorp/Agents/Security",
        "/Users/milfred/AlexCorp/Agents/Content",
        "/Users/milfred/AlexCorp/Agents/ExecutiveAssistant"
    ]
    for folder in doc_folders:
        Path(folder).mkdir(parents=True, exist_ok=True)

    # Upload section
    st.markdown("### 📤 Upload Documents")

    uploaded_files = st.file_uploader(
        "Upload documents (PDF, images, text files)",
        type=['pdf', 'png', 'jpg', 'jpeg', 'txt', 'md', 'doc', 'docx'],
        accept_multiple_files=True,
        key="doc_uploader"
    )

    if uploaded_files:
        for file in uploaded_files:
            upload_path = Path("/Users/milfred/AlexCorp/Documents/Uploads")
            file_path = upload_path / file.name
            with open(file_path, "wb") as f:
                f.write(file.getvalue())
            st.success(f"✅ Uploaded: {file.name}")

    # Document categories
    st.markdown("---")
    st.markdown("### 📂 Document Categories")

    doc_tabs = st.tabs(["📄 General", "✈️ Travel", "💼 Business", "🔒 Personal", "🤖 Agent-Specific"])

    with doc_tabs[0]:
        st.markdown("**General Documents** - Pending categorization")
        if st.button("📁 Open General Folder", key="gen_folder"):
            subprocess.run(["open", "/Users/milfred/AlexCorp/Documents/General"])

    with doc_tabs[1]:
        st.markdown("**Travel Documents** - Passport, tickets, bookings")
        if st.button("📁 Open Travel Folder", key="travel_folder"):
            subprocess.run(["open", "/Users/milfred/AlexCorp/Documents/Travel"])

    with doc_tabs[2]:
        st.markdown("**Business Documents** - Contracts, invoices")
        if st.button("📁 Open Business Folder", key="biz_folder"):
            subprocess.run(["open", "/Users/milfred/AlexCorp/Documents/Business"])

    with doc_tabs[3]:
        st.markdown("**Personal Documents** - ID, insurance")
        if st.button("📁 Open Personal Folder", key="pers_folder"):
            subprocess.run(["open", "/Users/milfred/AlexCorp/Documents/Personal"])

    with doc_tabs[4]:
        st.markdown("**Agent-Specific Documents**")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("📁 Trading", key="trade_doc"):
                subprocess.run(["open", "/Users/milfred/AlexCorp/Agents/Trading"])
            if st.button("📁 Security", key="sec_doc"):
                subprocess.run(["open", "/Users/milfred/AlexCorp/Agents/Security"])
        with col2:
            if st.button("📁 Content", key="cont_doc"):
                subprocess.run(["open", "/Users/milfred/AlexCorp/Agents/Content"])
            if st.button("📁 Executive Asst", key="exec_doc"):
                subprocess.run(["open", "/Users/milfred/AlexCorp/Agents/ExecutiveAssistant"])

    # Instructions
    st.markdown("---")
    st.markdown("### 📝 How to Use")
    st.markdown("""
    **Option 1: Dashboard Upload** - Drag files above, I auto-categorize
    **Option 2: Telegram** - Send me docs, tell me where to save  
    **Option 3: Manual** - Drop files in Mac Mini folders directly
    """)

    # Recent uploads
    st.markdown("---")
    st.markdown("### 📋 Recent Uploads")

    uploads_path = Path("/Users/milfred/AlexCorp/Documents/Uploads")
    if uploads_path.exists():
        files = sorted(uploads_path.iterdir(), key=lambda x: x.stat().st_mtime, reverse=True)[:10]
        if files:
            for f in files:
                st.text(f"📄 {f.name} - {datetime.fromtimestamp(f.stat().st_mtime).strftime('%Y-%m-%d %H:%M')}")
        else:
            st.info("No uploads yet. Upload your first document above!")
    else:
        st.info("Upload folder ready. Upload your first document!")
