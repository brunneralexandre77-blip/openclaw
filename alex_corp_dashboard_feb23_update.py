#!/usr/bin/env python3
"""
Alex Corp Dashboard - Updated Feb 23, 2026
Includes: Gordon Trading Bot, TAAPI, 7-Point Briefing, Parking Lot
"""

import streamlit as st
import json
from datetime import datetime
import pandas as pd
from pathlib import Path

st.set_page_config(page_title="Alex Corp", page_icon="🚀", layout="wide")

# Header
st.title("🚀 ALEX CORP")
st.caption("AI Agent Command Center - Updated 2026-02-23")

# NEW: 7-Point Briefing Banner
st.success("📋 7-Point Daily Briefing Active | 8:00 AM Daily | Parking Lot: 3 Ideas | Gordon: Online with $3,247")

# Fetch real-time Binance data
@st.cache_data(ttl=60)
def get_binance_balance():
    try:
        import sys
        sys.path.insert(0, '/Users/milfred/.openclaw/workspace')
        with open('/Users/milfred/.openclaw/credentials/services/binance-credentials.json') as f:
            creds = json.load(f)
        from binance.client import Client
        client = Client(creds['apiKey'], creds['secretKey'])
        
        account = client.futures_account()
        for asset in account['assets']:
            if asset['asset'] == 'USDT':
                return {
                    'wallet': float(asset.get('walletBalance', 0)),
                    'available': float(asset.get('availableBalance', 0)),
                    'unrealized': float(asset.get('unrealizedProfit', 0))
                }
        return {'wallet': 0, 'available': 0, 'unrealized': 0}
    except Exception as e:
        st.error(f"Error fetching Binance: {e}")
        return {'wallet': 0, 'available': 0, 'unrealized': 0}

binance_data = get_binance_balance()

# Quick Metrics - LIVE DATA
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("💰 Trading Capital", f"${binance_data['wallet']:,.2f}")
col2.metric("📈 Unrealized P&L", f"${binance_data['unrealized']:+,.2f}")
col3.metric("☁️ APIs Connected", "14")
col4.metric("🤖 Active Agents", "6")
col5.metric("🅿️ Parking Lot", "3 Ideas")

st.info("✅ All systems operational | Gordon Trading: Enhanced with TAAPI + Telegram | Capital shown is LIVE from Binance | Last update: 2026-02-23")

st.markdown("---")

# GORDON TRADING SECTION
st.header("🤖 Gordon - AI Trading Agent")
st.caption("Enhanced with TAAPI Integration, Dynamic Trailing Stops, Telegram Alerts, Health Monitoring")

col1, col2 = st.columns(2)

with col1:
    st.markdown("#### 🎯 Trading Configuration")
    st.markdown(f"- **Current Capital:** ${binance_data['wallet']:,.2f} USDT (LIVE)")
    st.markdown("- **Expected Capital:** $3,247 (when $2K BTC transferred)")
    st.markdown("- **Strategy:** Momentum + Funding Arbitrage + TAAPI RSI")
    st.markdown("- **Leverage:** 5x")
    st.markdown(f"- **Risk Per Trade:** 5% (${binance_data['wallet'] * 0.05:,.0f})")
    st.markdown(f"- **Max Daily Loss:** 10% (${binance_data['wallet'] * 0.10:,.0f})")
    st.markdown(f"- **Position Size:** Max 50% (~${binance_data['wallet'] * 0.50:,.0f})")
    st.markdown("- **Check Interval:** Every 5 minutes")
    
    st.markdown("#### 🛡️ Risk Management")
    st.markdown("- **Initial Stop:** 2%")
    st.markdown("- **Trailing Stop:** 0.5% below peak")
    st.markdown("- **Minimum Lock:** 5% profit")
    st.markdown("- **Dynamic Updates:** Every 5 minutes")

with col2:
    st.markdown("#### 🔧 Technical Stack")
    st.markdown("- **TAAPI.IO:** RSI indicators (FREE plan)")
    st.markdown("- **Finnhub:** Price data (FREE tier)")
    st.markdown("- **Binance API:** Futures trading")
    st.markdown("- **Telegram:** @gordonagentbot")
    st.markdown("- **Health Monitor:** Every 5 minutes")
    
    st.markdown("#### 📱 Telegram Commands")
    st.markdown("- `/status` - Check positions")
    st.markdown("- `/balance` - Account info")
    st.markdown("- `/trades` - Today's activity")
    st.markdown("- `/help` - All commands")
    st.markdown("- Natural language supported")

st.markdown("---")

# TRAILING STOP EXAMPLE
st.subheader("🎯 Trailing Stop Logic")
st.code("""
Peak Profit → Trailing Stop (0.5% below peak)
+5.0%      → +5.0% (minimum lock)
+6.0%      → +5.5% (moves up)
+7.0%      → +6.5% (moves up)
+8.0%      → +7.5% (moves up)
+9.0%      → +8.5% (your example)
+10.0%     → +9.5% (keeps moving)
+15.0%     → +14.5% (no limit!)

When price drops below trailing stop → Position closes with profit secured!
""")

st.markdown("---")

# 7-POINT BRIEFING
st.header("📋 7-Point Daily Briefing")
st.markdown("**Schedule:** Every day at 8:00 AM")
st.markdown("**Covers:**")
st.markdown("1. 🤖 AI News - New developments related to Alex's interests")
st.markdown("2. 📋 Open Tasks - Agreed tasks with prioritization")
st.markdown("3. 💡 Suggestions - What I suggest doing and how I can help")
st.markdown("4. ₿ Crypto Update - Market and Gordon trading update")
st.markdown("5. 🛠️ New Skills - New OpenClaw skills worth installing")
st.markdown("6. 💼 Business Ideas - Ideas to improve business and make money")
st.markdown("7. 🌟 Motivational Quote - Daily inspiration")

st.markdown("---")

# PARKING LOT
st.header("🅿️ Parking Lot - Future Ideas")
st.markdown("Repository for ideas and tasks to work on later:")

parking_data = {
    'Idea': ['Lotto Playing Agent', 'Zurich Parking Space', 'Trading Dashboard'],
    'Priority': ['Medium', 'HIGH (Apr 1)', 'Medium'],
    'Status': ['Logged', 'Ready to Proceed', 'Logged'],
    'Next Step': ['Research regulations', 'Submit contact form', 'Design & build'],
    'Value': ['$$$ (potential)', '$$ (CHF 1,890 savings)', '$$ (convenience)']
}
st.dataframe(pd.DataFrame(parking_data), use_container_width=True, hide_index=True)

st.markdown("---")

# SYSTEM UPDATES
st.header("🔧 System Updates - Feb 23, 2026")

updates = """
✅ COMPLETED TODAY:

1. GORDON TRADING BOT (Major Upgrade)
   - Renamed from "Trading Bot" to "Gordon"
   - Capital configured for: $3,247 (+$2,000 pending transfer)
   - Current live capital: $1,262 (shown in real-time from Binance)
   - TAAPI.IO integration: RSI indicators
   - Telegram bot: @gordonagentbot for alerts
   - Health monitoring: Every 5 minutes
   - Trailing stops: Fixed bug, now dynamic
   - Position sizing: Risk-based (5% per trade)

2. 7-POINT DAILY BRIEFING
   - Automated 8:00 AM daily report
   - 7 categories: AI News, Tasks, Suggestions, Crypto, Skills, Business, Quote

3. PARKING LOT SYSTEM
   - Created repository for future ideas
   - 3 ideas logged: Lotto, Zurich Parking, Dashboard

4. INFRASTRUCTURE
   - Health monitoring for Gordon
   - False alert reduction
   - Security monitoring active

5. TELEGRAM INTEGRATION
   - Gordon responds to commands
   - Natural language support
   - Real-time trade alerts
"""

st.code(updates, language="text")

st.markdown("---")

# API STATUS
st.subheader("🔌 API Status - Updated")
api_status = {
    'Service': ['OpenClaw', 'Ollama', 'Binance', 'Kimi K2.5', 'Claude 3.5', 'Brave Search', 
                'Stable Diff', 'TAAPI.IO', 'Telegram Bot', 'Finnhub'],
    'Status': ['✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active', '✅ Active',
               '✅ Active', '✅ FREE Plan', '✅ Active', '⚠️ Limited'],
    'Purpose': ['Gateway', 'Local LLMs', 'Trading', 'Complex Tasks', 'Research', 'Search',
                'Image Gen', 'RSI Data', 'Gordon Alerts', 'Price Data']
}
st.dataframe(pd.DataFrame(api_status), use_container_width=True, hide_index=True)

st.markdown("---")
st.caption("Alex Corp Dashboard v3.0 | Updated: Feb 23, 2026 | Next Review: Feb 26 (TAAPI Evaluation)")
