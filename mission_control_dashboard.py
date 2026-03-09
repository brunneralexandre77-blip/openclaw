# Mission Control Dashboard - Nouga
# Created: March 6, 2026

import streamlit as st
from datetime import datetime

# Page config
st.set_page_config(
    page_title="Mission Control | Nouga",
    page_icon="🎯",
    layout="wide"
)

# Title
st.markdown("# 🎯 Mission Control")
st.markdown("### Nouga - AI-Powered Operations")
st.markdown("---")

# Sidebar
st.sidebar.markdown("# 🏢 Nouga")
st.sidebar.markdown("**CEO:** Alex Brunner")
st.sidebar.markdown("---")

# Navigation
page = st.sidebar.radio(
    "Navigate",
    ["🏠 Home", "👥 Team", "📊 Trading", "🌐 Website", "🤖 Agents & Skills"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Quick Links**")
st.sidebar.markdown("• Freqtrade: http://localhost:8080")
st.sidebar.markdown("• Claude Code: Terminal")
st.sidebar.markdown("• Cloudflare: dash.cloudflare.com")

# HOME PAGE
if page == "🏠 Home":
    st.markdown("## 🏠 Nouga Headquarters")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("### 📈 Trading")
        st.markdown("**Bot:** Gordon (Freqtrade)")
        st.markdown("**Strategy:** EnhancedTrendFollowing")
        st.markdown("**Mode:** Week 2 - Paper Trading")
        st.markdown("**Stake:** $200 / 2x leverage")
        st.markdown("**Status:** 🟢 Running")
    
    with col2:
        st.markdown("### 🌐 Website")
        st.markdown("**Domain:** nouga.ai")
        st.markdown("**Pages:** www, dashboard, mission")
        st.markdown("**Status:** 🟢 Live")
        st.markdown("**Protection:** Cloudflare Access")
    
    with col3:
        st.markdown("### 🤖 Agents")
        st.markdown("**Active:** 3 skills")
        st.markdown("• Supermemory 🧠")
        st.markdown("• Prompt Guard 🛡️")
        st.markdown("• QMD 🔍")
    
    st.markdown("---")
    
    # Active Projects
    st.markdown("## 📋 Active Projects")
    
    projects = [
        ("Trading Bot Optimization", "In Progress", "Claude Code", "Improve strategy performance"),
        ("Website Redesign", "Pending", "Claude Code", "Modern UI for nouga.ai"),
        ("Cloudflare SSO", "Pending", "Claude Code", "Gmail authentication"),
        ("Dashboard Development", "Pending", "Claude Code", "Real-time trading dashboard"),
    ]
    
    for name, status, owner, desc in projects:
        col1, col2, col3 = st.columns([2, 1, 2])
        with col1:
            st.markdown(f"**{name}**")
        with col2:
            badge = "🟢" if status == "In Progress" else "🟡"
            st.markdown(f"{badge} {status}")
        with col3:
            st.markdown(f"*{desc}*")
        st.markdown(f"<small>Owner: {owner}</small>", unsafe_allow_html=True)
        st.markdown("---")

# TEAM PAGE
elif page == "👥 Team":
    st.markdown("## 👥 Nouga Team")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 👤 Alex Brunner")
        st.markdown("**Role:** CEO & Founder")
        st.markdown("**Responsibilities:**")
        st.markdown("- Strategic decisions")
        st.markdown("- Final approvals")
        st.markdown("- Trading oversight")
        st.markdown("---")
        
        st.markdown("### 🤖 Milfred")
        st.markdown("**Role:** Chief of Staff")
        st.markdown("**Responsibilities:**")
        st.markdown("- Task coordination")
        st.markdown("- System management")
        st.markdown("- Daily operations")
    
    with col2:
        st.markdown("### 🛡️ Ernst")
        st.markdown("**Role:** Chief Quality Officer")
        st.markdown("**Responsibilities:**")
        st.markdown("- Quality audits")
        st.markdown("- Risk assessment")
        st.markdown("- Independent oversight")
        st.markdown("---")
        
        st.markdown("### 📊 Gordon")
        st.markdown("**Role:** Trading Bot")
        st.markdown("**Responsibilities:**")
        st.markdown("- Execute trades")
        st.markdown("- Risk management")
        st.markdown("- 24/7 monitoring")
    
    st.markdown("---")
    st.markdown("### 📈 Organizational Structure")
    st.markdown("```")
    st.markdown("Alex Brunner (CEO)")
    st.markdown("    ├── Milfred (Chief of Staff)")
    st.markdown("    ├── Ernst (CQO) - Independent")
    st.markdown("    └── Gordon (Trading Bot)")
    st.markdown("```")

# TRADING PAGE
elif page == "📊 Trading":
    st.markdown("## 📊 Trading Operations")
    
    st.markdown("### 🤖 Gordon - Trading Bot")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Current Balance", "$98.50", "-1.5%")
    with col2:
        st.metric("Week 2 Stake", "$200", "2x leverage")
    with col3:
        st.metric("Strategy", "EnhancedTrendFollowing", "Active")
    
    st.markdown("---")
    
    st.markdown("### 📈 Recent Trades")
    trades = [
        ("#5", "Long", "-$2.99", "Stop Loss", "2:27 AM"),
        ("#4", "?", "?", "?", "?"),
        ("#3", "Long", "$0.00", "Breakeven", "Mar 2-4"),
        ("#2", "Short", "-$3.19", "Stop Loss", "Feb 28"),
        ("#1", "Short", "+$1.69", "Profit", "Feb 27-28"),
    ]
    
    for num, direction, pnl, result, date in trades:
        col1, col2, col3, col4, col5 = st.columns([1, 1, 1, 2, 2])
        with col1:
            st.markdown(f"**{num}**")
        with col2:
            st.markdown(direction)
        with col3:
            color = "🟢" if "+" in pnl else "🔴" if "-" in pnl else "⚪"
            st.markdown(f"{color} {pnl}")
        with col4:
            st.markdown(result)
        with col5:
            st.markdown(f"<small>{date}</small>", unsafe_allow_html=True)
    
    st.markdown("---")
    st.markdown("**Access:** http://localhost:8080")

# WEBSITE PAGE
elif page == "🌐 Website":
    st.markdown("## 🌐 Nouga.ai")
    
    st.markdown("### 📍 Domains")
    st.markdown("- **www.nouga.ai** - Main website")
    st.markdown("- **trading.nouga.ai** - Trading dashboard (tunnel)")
    st.markdown("- **mission.nouga.ai** - Mission Control (tunnel)")
    
    st.markdown("---")
    
    st.markdown("### 🔐 Security")
    st.markdown("- Cloudflare Access protection")
    st.markdown("- Email PIN authentication")
    st.markdown("- (Gmail SSO coming soon)")
    
    st.markdown("---")
    
    st.markdown("### 🛠️ Development")
    st.markdown("**Status:** Pending Claude Code improvements")
    st.markdown("**Priority:**")
    st.markdown("1. Modern redesign")
    st.markdown("2. Trading dashboard")
    st.markdown("3. Gmail SSO")
    st.markdown("4. Mission Control integration")

# AGENTS & SKILLS PAGE
elif page == "🤖 Agents & Skills":
    st.markdown("## 🤖 Agents")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Core Team")
        st.markdown("**Milfred** - Chief of Staff")
        st.markdown("Coordinates tasks and operations")
        st.markdown("---")
        st.markdown("**Ernst** - Chief Quality Officer")
        st.markdown("Independent quality audits")
    
    with col2:
        st.markdown("### Specialized")
        st.markdown("**Claude Code** - Development")
        st.markdown("Complex coding and architecture")
        st.markdown("---")
        st.markdown("**Gordon** - Trading")
        st.markdown("Automated trading execution")
    
    st.markdown("---")
    
    st.markdown("## 🛠️ Active Skills")
    
    skills = [
        ("🧠 Supermemory", "Long-term memory", "Pro plan", "✅ Active"),
        ("🛡️ Prompt Guard", "Security defense", "Offline", "✅ Active"),
        ("🔍 QMD", "Document search", "Local", "✅ Active"),
    ]
    
    for name, purpose, plan, status in skills:
        col1, col2, col3, col4 = st.columns([2, 2, 2, 1])
        with col1:
            st.markdown(f"**{name}**")
        with col2:
            st.markdown(purpose)
        with col3:
            st.markdown(f"<small>{plan}</small>", unsafe_allow_html=True)
        with col4:
            st.markdown(status)
    
    st.markdown("---")
    st.markdown("### Available ACP Agents")
    st.markdown("Claude • Codex • Kimi • Gemini • Pi")

# Footer
st.markdown("---")
st.markdown("<center><small>Nouga Mission Control | Built with Streamlit</small></center>", unsafe_allow_html=True)
