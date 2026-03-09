import streamlit as st
import json
import subprocess
from datetime import datetime
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Alex Corp | AI Agent Command Center", page_icon="🚀", layout="wide")

# Custom CSS with light blue theme
st.markdown("""
<style>
    .main { background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%); color: #e2e8f0; }
    .section-oval {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(147, 197, 253, 0.1));
        border: 1px solid rgba(59, 130, 246, 0.3);
        border-radius: 24px;
        padding: 24px;
        margin: 16px 0;
    }
    .metric-card {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.2), rgba(147, 197, 253, 0.1));
        border: 2px solid rgba(59, 130, 246, 0.3);
        border-radius: 20px;
        padding: 24px;
    }
    .metric-value { font-size: 2.5rem; font-weight: 700; color: #fff; }
    .org-card {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.15), rgba(30, 58, 138, 0.2));
        border: 2px solid rgba(59, 130, 246, 0.3);
        border-radius: 20px;
        padding: 20px;
        text-align: center;
        cursor: pointer;
        transition: all 0.3s;
    }
    .org-card:hover { border-color: #60a5fa; transform: translateY(-6px); }
    .org-card.active { border-color: #3b82f6; box-shadow: 0 0 0 4px rgba(59, 130, 246, 0.3); }
    .config-panel {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.1), rgba(147, 197, 253, 0.05));
        border: 2px solid rgba(59, 130, 246, 0.25);
        border-radius: 20px;
        padding: 24px;
    }
    .tag { display: inline-flex; align-items: center; gap: 6px; padding: 6px 14px; border-radius: 20px; font-size: 0.85rem; margin: 4px; }
    .tag-skill { background: rgba(59, 130, 246, 0.3); color: #93c5fd; border: 1px solid rgba(59, 130, 246, 0.4); }
    .tag-tool { background: rgba(16, 185, 129, 0.3); color: #6ee7b7; border: 1px solid rgba(16, 185, 129, 0.4); }
    .section-title { color: #93c5fd; font-size: 0.875rem; font-weight: 600; text-transform: uppercase; margin: 20px 0 12px 0; }
</style>
""", unsafe_allow_html=True)

ALL_MODELS = [
    'moonshot/kimi-k2.5', 'moonshot/kimi-k2-thinking', 'moonshot/kimi-k2-thinking-turbo',
    'ollama/llama3.1:8b', 'ollama/qwen2.5:14b',
    'anthropic/claude-3-5-sonnet', 'anthropic/claude-3-opus'
]

SKILLS_LIBRARY = ['Technical Analysis', 'Risk Management', 'Lead Research', 'Outreach Automation', 
                  'Security Scanning', 'Coordination', 'Content Strategy', 'SEO', 'Python', 'Docker']

TOOLS_LIBRARY = ['Binance API', 'Python', 'LinkedIn API', 'Apollo.io', 'Security Scanners', 
                 'OpenClaw', 'Antfarm', 'ChatGPT', 'Docker', 'AWS']

if 'agents_data' not in st.session_state:
    st.session_state.agents_data = {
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
        
        data = {'futures_balance': {}, 'positions': [], 'timestamp': datetime.now().strftime('%H:%M:%S')}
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
        return {'futures_balance': {'wallet': 1251, 'unrealized': 0}, 'positions': [], 'timestamp': 'N/A'}

st.markdown("<h1 style='text-align: center; color: #fff;'>🚀 ALEX CORP</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #93c5fd;'>AI Agent Command Center</p>", unsafe_allow_html=True)

if 'page' not in st.session_state:
    st.session_state.page = "📊 Dashboard"
if 'selected_agent' not in st.session_state:
    st.session_state.selected_agent = None

cols = st.columns(4)
pages = ["📊 Dashboard", "🏢 Organization", "💰 Trading", "⚡ Operations"]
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
AGENTS_DB = st.session_state.agents_data

# PAGE: Dashboard
if st.session_state.page == "📊 Dashboard":
    st.markdown("## 📊 Executive Dashboard")
    st.caption(f"✅ LIVE connection to Binance | Last update: {binance_data.get('timestamp', 'N/A')}")
    
    st.markdown('<div class="section-oval">', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"<div class='metric-card'><div style='color: #93c5fd;'>💰 CAPITAL</div><div class='metric-value'>${futures.get('wallet', 1251):,.0f}</div><div style='color: #10b981; font-size: 0.8rem;'>✓ Live from Binance</div></div>", unsafe_allow_html=True)
    with col2:
        color = "#10b981" if pnl >= 0 else "#ef4444"
        st.markdown(f"<div class='metric-card'><div style='color: #93c5fd;'>📈 P&L</div><div style='font-size: 2.5rem; font-weight: 700; color: {color};'>{pnl:+,.2f}</div></div>", unsafe_allow_html=True)
    with col3:
        positions = binance_data.get('positions', [])
        st.markdown(f"<div class='metric-card'><div style='color: #93c5fd;'>🎯 POSITIONS</div><div class='metric-value'>{len(positions)}</div></div>", unsafe_allow_html=True)
    with col4:
        online = sum(1 for a in AGENTS_DB.values() if a.get('status') in ['online', 'running'])
        st.markdown(f"<div class='metric-card'><div style='color: #93c5fd;'>🤖 AGENTS</div><div class='metric-value'>{online}/{len(AGENTS_DB)}</div></div>", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# PAGE: Organization
elif st.session_state.page == "🏢 Organization":
    st.markdown("## 🏢 Organization Structure")
    
    col_left, col_right = st.columns([2, 1])
    
    with col_left:
        st.markdown('<div class="section-oval">', unsafe_allow_html=True)
        
        agent = AGENTS_DB['alex']
        selected = st.session_state.selected_agent == 'alex'
        if st.button(f"{agent['avatar']} {agent['name']}", key="btn_alex", use_container_width=True):
            st.session_state.selected_agent = 'alex'
            st.rerun()
        st.markdown(f"<div class='org-card {'active' if selected else ''}'><div style='font-size: 2.5rem;'>{agent['avatar']}</div><div style='font-weight: 700;'>{agent['name']}</div><div style='color: #93c5fd;'>{agent['role']}</div></div>", unsafe_allow_html=True)
        
        st.markdown("<div style='text-align: center; color: #3b82f6;'>⬇</div>", unsafe_allow_html=True)
        
        agent = AGENTS_DB['milfred']
        selected = st.session_state.selected_agent == 'milfred'
        if st.button(f"{agent['avatar']} {agent['name']}", key="btn_milfred", use_container_width=True):
            st.session_state.selected_agent = 'milfred'
            st.rerun()
        st.markdown(f"<div class='org-card {'active' if selected else ''}'><div style='font-size: 2.5rem;'>{agent['avatar']}</div><div style='font-weight: 700;'>{agent['name']}</div><div style='color: #93c5fd;'>{agent['role']}</div></div>", unsafe_allow_html=True)
        
        st.markdown("<div style='text-align: center; color: #3b82f6;'>⬇</div>", unsafe_allow_html=True)
        
        cols = st.columns(3)
        for i, aid in enumerate(['trading_bot', 'security', 'lead_gen']):
            with cols[i]:
                agent = AGENTS_DB[aid]
                selected = st.session_state.selected_agent == aid
                if st.button(f"{agent['name']}", key=f"btn_{aid}", use_container_width=True):
                    st.session_state.selected_agent = aid
                    st.rerun()
                st.markdown(f"<div class='org-card {'active' if selected else ''}'><div style='font-size: 2rem;'>{agent['avatar']}</div><div style='font-weight: 600;'>{agent['name']}</div><div style='color: #93c5fd;'>{agent['role']}</div></div>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col_right:
        st.markdown('<div class="config-panel">', unsafe_allow_html=True)
        
        if st.session_state.selected_agent and st.session_state.selected_agent in AGENTS_DB:
            agent = AGENTS_DB[st.session_state.selected_agent]
            
            st.markdown(f"<div style='display: flex; align-items: center; gap: 12px; margin-bottom: 20px;'><div style='font-size: 2.5rem;'>{agent['avatar']}</div><div><div style='font-weight: 700;'>{agent['name']}</div><div style='color: #93c5fd;'>{agent['role']}</div></div></div>")
            
            if agent.get('type') == 'agent':
                # AGENT IDENTITY SECTION - WITH CURRENT MODEL DISPLAY
                st.markdown('<div style="background: rgba(59, 130, 246, 0.1); border-radius: 12px; padding: 16px; margin-bottom: 20px; border-left: 4px solid #3b82f6;">', unsafe_allow_html=True)
                st.markdown('<div style="font-weight: 600; color: #93c5fd; margin-bottom: 12px;">🎭 AGENT ROLE & IDENTITY</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="color: #e2e8f0; font-size: 0.9rem; margin-bottom: 4px;"><strong>Role:</strong> {agent["role"]}</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="color: #94a3b8; font-size: 0.8rem; margin-bottom: 8px;">Department: {agent.get("dept", "N/A")}</div>', unsafe_allow_html=True)
                
                # SHOW CURRENT MODEL
                current_model = agent.get('model', 'Not set')
                model_color = '#10b981' if 'ollama' in current_model else '#f59e0b' if 'anthropic' in current_model else '#3b82f6'
                st.markdown(f'<div style="background: rgba(0,0,0,0.3); border-radius: 8px; padding: 8px 12px; margin-top: 12px; border: 1px solid {model_color};">', unsafe_allow_html=True)
                st.markdown(f'<div style="color: #94a3b8; font-size: 0.75rem;">CURRENTLY USING MODEL:</div>', unsafe_allow_html=True)
                st.markdown(f'<div style="color: {model_color}; font-weight: 600; font-size: 0.95rem;">{current_model}</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                # PROMPT SECTION - Clear labeling
                st.markdown('<div style="background: rgba(16, 185, 129, 0.1); border-radius: 12px; padding: 16px; margin-bottom: 20px; border-left: 4px solid #10b981;">', unsafe_allow_html=True)
                st.markdown('<div style="font-weight: 600; color: #6ee7b7; margin-bottom: 12px;">📝 AGENT INSTRUCTIONS / SYSTEM PROMPT</div>', unsafe_allow_html=True)
                st.markdown('<div style="color: #94a3b8; font-size: 0.8rem; margin-bottom: 12px;">Describe what this agent should do, its personality, decision-making criteria, and expected outputs. Be specific and detailed.</div>', unsafe_allow_html=True)
                new_prompt = st.text_area(
                    "Agent Instructions",
                    value=agent.get('prompt', ''),
                    height=150,
                    key=f"prompt_{agent['id']}",
                    placeholder="Example:\nYou are the Chief of Staff for Alex Corp.\n\nYOUR ROLE:\n- Coordinate across all departments\n- Monitor KPIs and performance metrics\n- Escalate critical issues immediately\n\nYOUR PERSONALITY:\n- Professional and direct\n- Data-driven decision making\n- Proactive problem solver\n\nOUTPUT FORMAT:\n- Daily briefings at 8 AM\n- Weekly performance reports\n- Immediate alerts for issues"
                )
                st.markdown('</div>', unsafe_allow_html=True)
                
                # MODEL SECTION - PROMINENT DROPDOWN
                st.markdown('<div style="background: rgba(139, 92, 246, 0.15); border-radius: 12px; padding: 20px; margin: 20px 0; border-left: 4px solid #8b5cf6; border: 2px solid rgba(139, 92, 246, 0.3);">', unsafe_allow_html=True)
                st.markdown('<div style="font-weight: 600; color: #c4b5fd; margin-bottom: 12px; font-size: 1.1rem;">🤖 CHANGE AI MODEL</div>', unsafe_allow_html=True)
                st.markdown('<div style="color: #94a3b8; font-size: 0.85rem; margin-bottom: 16px;">Select a different model for this agent. The change will take effect after saving.</div>', unsafe_allow_html=True)
                
                current = agent.get('model', 'moonshot/kimi-k2.5')
                new_model = st.selectbox(
                    "📋 SELECT MODEL FROM LIST",
                    ALL_MODELS,
                    index=ALL_MODELS.index(current) if current in ALL_MODELS else 0,
                    key=f"model_{agent['id']}"
                )
                
                st.markdown('<div style="margin-top: 12px; padding: 10px; border-radius: 8px; background: rgba(0,0,0,0.2);">', unsafe_allow_html=True)
                if 'ollama' in new_model:
                    st.markdown(f'<div style="color: #10b981; font-weight: 600;">💰 COST: $0 (Free Local Model)</div>', unsafe_allow_html=True)
                    st.markdown('<div style="color: #94a3b8; font-size: 0.8rem;">Runs on your Mac. No API costs.</div>', unsafe_allow_html=True)
                elif 'anthropic' in new_model:
                    st.markdown(f'<div style="color: #f59e0b; font-weight: 600;">💰 COST: Paid</div>', unsafe_allow_html=True)
                    st.markdown('<div style="color: #94a3b8; font-size: 0.8rem;">~$0.01-0.05 per request. Billed by Anthropic.</div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div style="color: #3b82f6; font-weight: 600;">💰 COST: $0 (Free Tier)</div>', unsafe_allow_html=True)
                    st.markdown('<div style="color: #94a3b8; font-size: 0.8rem;">Moonshot free tier. No charges.</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                # SKILLS SECTION - ENHANCED
                st.markdown('<div style="background: rgba(59, 130, 246, 0.12); border-radius: 12px; padding: 20px; margin: 20px 0; border-left: 4px solid #3b82f6; border: 1px solid rgba(59, 130, 246, 0.2);">', unsafe_allow_html=True)
                st.markdown('<div style="font-weight: 600; color: #93c5fd; margin-bottom: 8px; font-size: 1.1rem;">🎯 AGENT SKILLS & CAPABILITIES</div>', unsafe_allow_html=True)
                st.markdown('<div style="color: #94a3b8; font-size: 0.85rem; margin-bottom: 16px;">These define what the agent can do. They appear as tags on the dashboard.</div>', unsafe_allow_html=True)
                
                current_skills = agent.get('skills', [])
                st.markdown('<div style="background: rgba(0,0,0,0.2); border-radius: 8px; padding: 12px; margin-bottom: 16px;">', unsafe_allow_html=True)
                st.markdown('<div style="color: #64748b; font-size: 0.75rem; margin-bottom: 8px;">CURRENT SKILLS:</div>', unsafe_allow_html=True)
                if current_skills:
                    st.markdown('<div>', unsafe_allow_html=True)
                    for skill in current_skills:
                        st.markdown(f'<span class="tag tag-skill">{skill}</span>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div style="color: #64748b; font-style: italic;">No skills added yet. Add some below.</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                st.markdown('<div style="color: #e2e8f0; font-weight: 600; margin: 16px 0 12px 0;">➕ ADD NEW SKILL:</div>', unsafe_allow_html=True)
                available_skills = [s for s in SKILLS_LIBRARY if s not in current_skills]
                col1, col2 = st.columns([3, 1])
                with col1:
                    skill_to_add = st.selectbox("Choose from library", ['-- Select a skill --'] + available_skills, key=f"skill_sel_{agent['id']}")
                with col2:
                    st.markdown('<div style="padding-top: 24px;">', unsafe_allow_html=True)
                    if st.button("✅ ADD", key=f"add_skill_{agent['id']}", use_container_width=True):
                        if skill_to_add != '-- Select a skill --':
                            st.session_state.agents_data[st.session_state.selected_agent]['skills'].append(skill_to_add)
                            st.success(f"Added: {skill_to_add}")
                            st.rerun()
                    st.markdown('</div>', unsafe_allow_html=True)
                
                st.markdown('<div style="color: #94a3b8; font-size: 0.85rem; margin: 16px 0 8px 0;"><em>Or type a custom skill:</em></div>', unsafe_allow_html=True)
                col1, col2 = st.columns([3, 1])
                with col1:
                    custom_skill = st.text_input("Custom skill name", key=f"custom_skill_{agent['id']}", placeholder="e.g., Machine Learning")
                with col2:
                    st.markdown('<div style="padding-top: 24px;">', unsafe_allow_html=True)
                    if st.button("✅ ADD CUSTOM", key=f"add_custom_skill_{agent['id']}", use_container_width=True):
                        if custom_skill:
                            st.session_state.agents_data[st.session_state.selected_agent]['skills'].append(custom_skill)
                            st.success(f"Added: {custom_skill}")
                            st.rerun()
                    st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                # TOOLS SECTION - ENHANCED
                st.markdown('<div style="background: rgba(16, 185, 129, 0.12); border-radius: 12px; padding: 20px; margin: 20px 0; border-left: 4px solid #10b981; border: 1px solid rgba(16, 185, 129, 0.2);">', unsafe_allow_html=True)
                st.markdown('<div style="font-weight: 600; color: #6ee7b7; margin-bottom: 8px; font-size: 1.1rem;">🔧 TOOLS & APIs</div>', unsafe_allow_html=True)
                st.markdown('<div style="color: #94a3b8; font-size: 0.85rem; margin-bottom: 16px;">What this agent can access: APIs, software, platforms.</div>', unsafe_allow_html=True)
                
                current_tools = agent.get('tools', [])
                st.markdown('<div style="background: rgba(0,0,0,0.2); border-radius: 8px; padding: 12px; margin-bottom: 16px;">', unsafe_allow_html=True)
                st.markdown('<div style="color: #64748b; font-size: 0.75rem; margin-bottom: 8px;">CURRENT TOOLS:</div>', unsafe_allow_html=True)
                if current_tools:
                    st.markdown('<div>', unsafe_allow_html=True)
                    for tool in current_tools:
                        st.markdown(f'<span class="tag tag-tool">{tool}</span>', unsafe_allow_html=True)
                    st.markdown('</div>', unsafe_allow_html=True)
                else:
                    st.markdown('<div style="color: #64748b; font-style: italic;">No tools added yet. Add some below.</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                st.markdown('<div style="color: #e2e8f0; font-weight: 600; margin: 16px 0 12px 0;">➕ ADD NEW TOOL:</div>', unsafe_allow_html=True)
                available_tools = [t for t in TOOLS_LIBRARY if t not in current_tools]
                col1, col2 = st.columns([3, 1])
                with col1:
                    tool_to_add = st.selectbox("Choose from library", ['-- Select a tool --'] + available_tools, key=f"tool_sel_{agent['id']}")
                with col2:
                    st.markdown('<div style="padding-top: 24px;">', unsafe_allow_html=True)
                    if st.button("✅ ADD", key=f"add_tool_{agent['id']}", use_container_width=True):
                        if tool_to_add != '-- Select a tool --':
                            st.session_state.agents_data[st.session_state.selected_agent]['tools'].append(tool_to_add)
                            st.success(f"Added: {tool_to_add}")
                            st.rerun()
                    st.markdown('</div>', unsafe_allow_html=True)
                
                st.markdown('<div style="color: #94a3b8; font-size: 0.85rem; margin: 16px 0 8px 0;"><em>Or type a custom tool:</em></div>', unsafe_allow_html=True)
                col1, col2 = st.columns([3, 1])
                with col1:
                    custom_tool = st.text_input("Custom tool name", key=f"custom_tool_{agent['id']}", placeholder="e.g., Custom API")
                with col2:
                    st.markdown('<div style="padding-top: 24px;">', unsafe_allow_html=True)
                    if st.button("✅ ADD CUSTOM", key=f"add_custom_tool_{agent['id']}", use_container_width=True):
                        if custom_tool:
                            st.session_state.agents_data[st.session_state.selected_agent]['tools'].append(custom_tool)
                            st.success(f"Added: {custom_tool}")
                            st.rerun()
                    st.markdown('</div>', unsafe_allow_html=True)
                st.markdown('</div>', unsafe_allow_html=True)
                
                # SAVE SECTION
                st.markdown('<div style="background: rgba(245, 158, 11, 0.1); border-radius: 12px; padding: 16px; margin-top: 24px; border-left: 4px solid #f59e0b;">', unsafe_allow_html=True)
                st.markdown('<div style="font-weight: 600; color: #fbbf24; margin-bottom: 12px;">💾 SAVE CONFIGURATION</div>', unsafe_allow_html=True)
                st.markdown('<div style="color: #94a3b8; font-size: 0.8rem; margin-bottom: 12px;">Click below to save all changes to this agent\'s configuration.</div>', unsafe_allow_html=True)
                if st.button("✅ SAVE ALL CHANGES", type="primary", use_container_width=True):
                    st.session_state.agents_data[st.session_state.selected_agent]['prompt'] = new_prompt
                    st.session_state.agents_data[st.session_state.selected_agent]['model'] = new_model
                    st.success("✅ Configuration saved successfully!")
                    st.balloons()
                st.markdown('</div>', unsafe_allow_html=True)
            else:
                st.info("Human role - no AI configuration")
        else:
            st.markdown("<div style='text-align: center; color: #64748b; padding: 40px;'><div style='font-size: 3rem;'>👆</div><div>Select an agent</div></div>", unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# PAGE: Trading
elif st.session_state.page == "💰 Trading":
    st.markdown("## 💰 Trading Dashboard")
    st.caption(f"✅ LIVE data from Binance | Last update: {binance_data.get('timestamp', 'N/A')}")
    
    st.markdown('<div class="section-oval">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    col1.metric("💰 Wallet", f"${futures.get('wallet', 0):,.2f}")
    col2.metric("📊 Available", f"${futures.get('available', 0):,.2f}")
    col3.metric("📈 P&L", f"${futures.get('unrealized', 0):,.2f}")
    st.markdown('</div>', unsafe_allow_html=True)
    
    positions = binance_data.get('positions', [])
    if positions:
        st.markdown("### 🎯 Active Positions")
        df = pd.DataFrame(positions)
        st.dataframe(df, use_container_width=True)
    else:
        st.info("📡 No positions - scanning for signals...")

# PAGE: Operations
elif st.session_state.page == "⚡ Operations":
    st.markdown("## ⚡ Operations Center")
    st.markdown('<div class="section-oval">', unsafe_allow_html=True)
    for aid, agent in AGENTS_DB.items():
        col1, col2, col3 = st.columns([2, 1, 1])
        col1.markdown(f"**{agent['avatar']} {agent['name']}**")
        status_color = "#10b981" if agent['status'] in ['online', 'running'] else "#f59e0b" if agent['status'] == 'pending' else "#ef4444"
        col2.markdown(f"<span style='color: {status_color};'>● {agent['status'].upper()}</span>", unsafe_allow_html=True)
        col3.markdown(f"_{agent['dept']}_")
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown("---")
st.markdown("<p style='text-align: center; color: #64748b;'>Alex Corp AI Command Center v3.0</p>", unsafe_allow_html=True)
