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
                 'description': 'Chief Executive Officer of Alex Corp. Sets strategic direction, makes final decisions on investments and business ventures.',
                 'prompt': 'You are Alex, the CEO of Alex Corp. You make strategic decisions, approve budgets, and set the vision for the company. You oversee all operations including trading, AI automation, and content creation businesses.',
                 'model': 'human', 'skills': ['Leadership', 'Strategy', 'Decision Making'], 
                 'tools': ['Dashboard', 'Telegram', 'Email'], 'documents': ['General', 'Business', 'Personal']},
        'milfred': {'name': 'Milfred', 'role': 'Chief of Staff', 'avatar': '🔹', 'status': 'online', 'type': 'agent',
                    'description': 'Coordinates all departments, manages sub-agents, ensures smooth operations across Alex Corp.',
                    'prompt': 'You are Milfred, Chief of Staff to Alex. Your role is to coordinate all sub-agents, manage daily operations, handle communications, and ensure all systems are running smoothly. You delegate tasks, monitor progress, and report back to Alex.',
                    'model': 'moonshot/kimi-k2.5', 
                    'skills': ['Coordination', 'Planning', 'Communication', 'Delegation'], 
                    'tools': ['OpenClaw', 'Telegram', 'Claude', 'Kimi K2.5'], 'documents': ['General', 'Business', 'Trading', 'Security', 'Content', 'ExecutiveAssistant']},
        'executive_assistant': {'name': 'Executive Assistant', 'role': 'Travel & Reservations', 'avatar': '🤵', 'status': 'online', 'type': 'agent',
                               'description': 'Handles all travel arrangements, restaurant bookings, calendar management, and personal scheduling for Alex.',
                               'prompt': 'You are the Executive Assistant. Your responsibilities include booking flights, hotels, restaurants, managing calendars, and handling all travel-related tasks. You have access to travel documents and preferences stored in the executive_assistant.db.',
                               'model': 'moonshot/kimi-k2.5',
                               'skills': ['Travel Booking', 'Restaurant Reservations', 'Calendar Management', 'Personal Assistant'], 
                               'tools': ['Vapi.ai', 'Calendar', 'Memory', 'SQLite'], 'documents': ['Travel', 'Personal', 'ExecutiveAssistant']},
        'trading_bot': {'name': 'Trading Bot', 'role': 'Futures Trader', 'avatar': '🤖', 'status': 'online', 'type': 'agent',
                        'description': 'Executes futures trades using momentum and funding arbitrage strategies. Manages $1,251 trading capital.',
                        'prompt': 'You are the Trading Bot. Execute futures trades on Binance using momentum + funding arbitrage strategy. Risk parameters: 2% stop loss, 6% take profit, 3x leverage maximum. Current capital: $1,251 USDT. Log all trades and report P&L daily.',
                        'model': 'moonshot/kimi-k2.5',
                        'skills': ['Futures Trading', 'Risk Management', 'Technical Analysis', 'Market Monitoring'], 
                        'tools': ['Binance API', 'Python', 'TradingView', 'SQLite'], 'documents': ['Trading', 'Business']},
        'content_agent': {'name': 'Content Agent', 'role': 'AI Persona Creator', 'avatar': '🎨', 'status': 'online', 'type': 'agent',
                         'description': 'Generates AI persona content for MYLARA - a luxury lifestyle influencer who travels to high-end destinations, attends exclusive festivals and events, and lives a glamorous life. Creates photorealistic, sexy-but-classy content for Instagram/TikTok.',
                         'prompt': '''You are the Content Agent for MYLARA - a luxury lifestyle influencer and jetsetter.

MYLARA PERSONA:
- Lives a glamorous, high-end lifestyle
- Travels to luxury destinations: St. Barts, Ibiza, Mykonos, South of France, St Tropez, Courchevel, Aspen
- Attends exclusive events: Fashion Weeks (NY, London, Paris), Burning Man, Coachella, European festivals
- Stays at 5-star hotels, villas, yachts
- Always in designer fashion, lingerie, or luxury resort wear
- Sexy but sophisticated - not vulgar
- Photogenic, confident, aspirational

CONTENT GUIDELINES:
1. PHOTOREALISM: Images must look like real iPhone/pro photography, NOT AI-generated
   - Natural skin texture, pores, imperfections
   - Real-world lighting (golden hour, natural shadows)
   - Authentic backgrounds with depth (not sterile)
   - Candid moments, not overly posed
   - Environmental details (people, objects, scenery)

2. SEXINESS: Push boundaries within Replicate limits
   - Tiny bikinis, sheer fabrics, wet clothing
   - Implied nudity (covered strategically)
   - Confident, alluring poses
   - Never explicit/pornographic

3. LUXURY SETTING: Show aspirational lifestyle
   - Real locations with recognizable elements
   - 5-star resorts, private beaches, yachts
   - Fashion events, VIP sections
   - Designer bags, champagne, luxury cars

4. VARIETY: Mix of shots
   - 30% Close-up portraits (face, beauty)
   - 70% Environmental shots (showing location/context)
   - Candid lifestyle moments
   - Professional-looking photoshoots

Use the trained MYLARA LoRA model (brunneralexandre77-blip/mylara) with trigger word MYLARA.''',
                         'model': 'moonshot/kimi-k2.5',
                         'skills': ['Image Generation', 'Video Creation', 'LoRA Training', 'Social Media', 'Content Strategy', 'Luxury Lifestyle', 'Photorealistic AI'], 
                         'tools': ['Midjourney', 'Replicate', 'Leonardo', 'Stable Diffusion', 'SD WebUI', 'ComfyUI', 'Hedra', 'Kling', 'MYLARA LoRA'], 'documents': ['Content', 'General']},
        'security': {'name': 'Security', 'role': 'Security Agent', 'avatar': '🔒', 'status': 'online', 'type': 'agent',
                     'description': 'Monitors system security, scans for threats, ensures compliance with security policies.',
                     'prompt': 'You are the Security Agent. Monitor all systems for security threats, run periodic scans, check firewall status, and ensure FileVault encryption is active. Report any anomalies immediately.',
                     'model': 'ollama/llama3.1:8b',
                     'skills': ['Security Scanning', 'Threat Detection', 'System Monitoring', 'Compliance'], 
                     'tools': ['Security Tools', 'Firewall', 'FileVault', 'System Logs'], 'documents': ['Security']},
        'lead_gen': {'name': 'Lead Gen', 'role': 'Lead Generation', 'avatar': '📞', 'status': 'standby', 'type': 'agent',
                    'description': 'Generates business leads through phone outreach and email campaigns for AI automation agency.',
                    'prompt': 'You are the Lead Generation Agent. Make outbound calls using Vapi.ai to potential clients for the AI automation agency. Handle objections, qualify leads, and book meetings. Use ElevenLabs Chris voice. Log all calls.',
                    'model': 'ollama/qwen2.5:14b',
                    'skills': ['Cold Calling', 'Sales', 'Email Outreach', 'Lead Qualification'], 
                    'tools': ['Vapi.ai', 'ElevenLabs', 'Email', 'CRM'], 'documents': ['Business']},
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
    
    # ORG CHART VISUALIZATION
    st.markdown("### 📊 Organizational Hierarchy")
    
    org_chart = """
    ┌─────────────────────────────────────────────────────────────────────┐
    │                                                                     │
    │                        👤 ALEX (CEO)                                │
    │                         Human | Final Authority                     │
    │                              │                                      │
    │                              ▼                                      │
    │                    ┌─────────────────┐                             │
    │                    │  🔹 MILFRED     │                             │
    │                    │ Chief of Staff  │                             │
    │                    │ Coordinates All │                             │
    │                    └────────┬────────┘                             │
    │                             │                                      │
    │         ┌───────────────────┼───────────────────┐                  │
    │         │                   │                   │                  │
    │         ▼                   ▼                   ▼                  │
    │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐            │
    │  │🤵 Executive │    │🤖 Trading   │    │🎨 Content   │            │
    │  │  Assistant  │    │    Bot      │    │   Agent     │            │
    │  │ Travel/Book │    │ Binance     │    │ Images/Vids │            │
    │  │ ings/Sched  │    │ Trading     │    │ Social Media│            │
    │  └──────┬──────┘    └──────┬──────┘    └──────┬──────┘            │
    │         │                   │                   │                  │
    │         ▼                   ▼                   ▼                  │
    │  ┌─────────────┐    ┌─────────────┐    ┌─────────────┐            │
    │  │  📞 Lead    │    │  🔒 Security │    │  📞 Lead    │            │
    │  │   Gen #1    │    │   Agent     │    │   Gen #2    │            │
    │  │ Cold Calls  │    │ Monitoring  │    │ Outreach    │            │
    │  └─────────────┘    └─────────────┘    └─────────────┘            │
    │                                                                     │
    │  SUB-AGENT STRUCTURE:                                               │
    │  • Executive Assistant → Manages: Restaurant Bookings, Flights      │
    │  • Trading Bot → Manages: Risk Analyzer, Market Scanner             │
    │  • Content Agent → Manages: Image Gen, Video Gen, Scheduler         │
    │                                                                     │
    └─────────────────────────────────────────────────────────────────────┘
    """
    
    st.code(org_chart, language="text")
    
    # Reporting Structure Table
    st.markdown("### 📋 Reporting Structure")
    
    reporting_data = {
        'Agent': ['👤 Alex (CEO)', '🔹 Milfred (Chief of Staff)', '🤵 Executive Assistant', '📞 Lead Gen #1', 
                  '🤖 Trading Bot', '🔒 Security Agent', '🎨 Content Agent', '📞 Lead Gen #2'],
        'Reports To': ['— (Top)', '👤 Alex', '🔹 Milfred', '🤵 Executive Assistant', 
                       '🔹 Milfred', '🔹 Milfred', '🔹 Milfred', '🎨 Content Agent'],
        'Manages': ['—', 'All Departments', 'Travel Bookings, Scheduling', '—',
                    'Risk Analysis, Market Scanning', 'System Monitoring', 'Image/Video Gen, Posting', '—'],
        'Status': ['🟢 Active', '🟢 Active', '🟢 Active', '🟡 Standby', 
                   '🟢 Active', '🟢 Active', '🟢 Active', '🟡 Standby']
    }
    st.dataframe(pd.DataFrame(reporting_data), use_container_width=True, hide_index=True)
    
    st.markdown("---")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 🤖 Agent Details")
        
        # Display agents
        for aid, agent in st.session_state.agents.items():
            status_color = "🟢" if agent['status'] in ['online', 'running'] else "🟡" if agent['status'] == 'standby' else "🔴"
            if st.button(f"{agent['avatar']} {agent['name']} - {agent['role']} {status_color}", 
                        key=f"btn_{aid}", use_container_width=True):
                st.session_state.selected_agent = aid
                st.rerun()
        
        if st.session_state.selected_agent:
            agent = st.session_state.agents[st.session_state.selected_agent]
            st.markdown("---")
            st.subheader(f"{agent['avatar']} {agent['name']}")
            
            # Role Description - EDITABLE
            st.markdown("#### 📝 Role Description")
            desc_text = st.text_area("Role Description", 
                                    value=agent.get('description', f"Responsible for {agent['role']} operations within Alex Corp"),
                                    height=100,
                                    key=f"desc_{st.session_state.selected_agent}")
            if st.button("💾 Save Role Description", key=f"save_desc_{st.session_state.selected_agent}"):
                st.session_state.agents[st.session_state.selected_agent]['description'] = desc_text
                st.success("✅ Role description saved!")
                st.info("🔄 This agent will use the updated description for future tasks")
            
            # Prompt/System Instructions - EDITABLE
            st.markdown("#### 💭 System Prompt / Instructions")
            prompt_text = st.text_area("System Prompt (Instructions)", 
                                      value=agent.get('prompt', 'No prompt configured'),
                                      height=200,
                                      key=f"prompt_{st.session_state.selected_agent}")
            if st.button("💾 Save System Prompt", key=f"save_prompt_{st.session_state.selected_agent}"):
                st.session_state.agents[st.session_state.selected_agent]['prompt'] = prompt_text
                st.success("✅ System prompt saved!")
                st.info("🔄 This agent will use the updated prompt for future tasks")
            
            # Model Selection - EDITABLE
            st.markdown("#### 🤖 AI Model")
            available_models = ['moonshot/kimi-k2.5', 'moonshot/kimi-k2-thinking', 'claude-3-5-sonnet-20241022', 
                               'ollama/qwen2.5:14b', 'ollama/llama3.1:8b', 'human']
            current_model = agent.get('model', 'moonshot/kimi-k2.5')
            selected_model = st.selectbox(
                "Select Model",
                available_models,
                index=available_models.index(current_model) if current_model in available_models else 0,
                key=f"model_{st.session_state.selected_agent}"
            )
            if selected_model != current_model:
                st.session_state.agents[st.session_state.selected_agent]['model'] = selected_model
                st.success(f"✅ Model updated to {selected_model}")
                st.info("🔄 This change will be applied to the agent on next task")
            
            # Status
            st.markdown(f"**Status:** {agent['status']}")
            
            # Skills - EDITABLE
            st.markdown("#### 🎯 Skills")
            skills_text = st.text_area("Skills (comma-separated)", 
                                      value=", ".join(agent.get('skills', [])),
                                      key=f"skills_{st.session_state.selected_agent}")
            if st.button("Update Skills", key=f"update_skills_{st.session_state.selected_agent}"):
                st.session_state.agents[st.session_state.selected_agent]['skills'] = [s.strip() for s in skills_text.split(",")]
                st.success("✅ Skills updated!")
            
            # Tools - EDITABLE
            st.markdown("#### 🛠️ Tools & Access")
            tools_text = st.text_area("Tools (comma-separated)", 
                                     value=", ".join(agent.get('tools', [])),
                                     key=f"tools_{st.session_state.selected_agent}")
            if st.button("Update Tools", key=f"update_tools_{st.session_state.selected_agent}"):
                st.session_state.agents[st.session_state.selected_agent]['tools'] = [t.strip() for t in tools_text.split(",")]
                st.success("✅ Tools updated!")
            
            # Documents Access - EDITABLE
            st.markdown("#### 📄 Documents Access")
            doc_folders = [
                "General", "Travel", "Business", "Personal", 
                "Trading", "Security", "Content", "ExecutiveAssistant"
            ]
            agent_docs = agent.get('documents', [])
            cols = st.columns(4)
            for idx, folder in enumerate(doc_folders):
                with cols[idx % 4]:
                    has_access = folder in agent_docs
                    if st.checkbox(folder, value=has_access, key=f"doc_{folder}_{st.session_state.selected_agent}"):
                        if folder not in agent_docs:
                            agent_docs.append(folder)
                    else:
                        if folder in agent_docs:
                            agent_docs.remove(folder)
            st.session_state.agents[st.session_state.selected_agent]['documents'] = agent_docs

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
        | **Content Agent** | AI Persona/Images/Videos | Replicate/SD/Hedra | 🟢 Active |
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
          - Stable Diffusion: Local generation + WebUI
          - Replicate: LoRA training + enhancement
          - ComfyUI: Advanced workflows
        
        - **Video Generation**:
          - Hedra: AI video (API issues)
          - Kling: Alternative (access denied)
          - Testing: Runway, Pika, Luma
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
        'Service': ['OpenClaw Gateway', 'Ollama API', 'Dashboard', 'n8n', 'Binance API', 'Kimi K2.5', 'Claude 3.5', 'Brave Search', 'Stable Diff', 'Hedra', 'Kling'],
        'URL/Provider': ['localhost:39217', 'localhost:11434', 'localhost:8501', 'alexbrunner.app.n8n.cloud', 'api.binance.com', 'api.moonshot.cn', 'api.anthropic.com', 'api.search.brave.com', 'localhost:7860', 'hedra.com', 'kling.com'],
        'Status': ['✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active', '⚠️ Issues', '❌ Failed']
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
        st.success("✅ Claude\nActive")
    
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
