import streamlit as st
import json
import requests
from datetime import datetime
import pandas as pd

# Page config
st.set_page_config(
    page_title="Alex Corps - AI Agent Organization",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        padding: 1rem 0;
    }
    .agent-card {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 20px;
        margin: 10px 0;
        border-left: 5px solid #1f77b4;
    }
    .status-active {
        color: #00cc00;
        font-weight: bold;
    }
    .status-pending {
        color: #ff9900;
        font-weight: bold;
    }
    .status-offline {
        color: #ff0000;
        font-weight: bold;
    }
    .metric-box {
        background-color: #ffffff;
        border: 2px solid #e0e0e0;
        border-radius: 10px;
        padding: 20px;
        text-align: center;
    }
    .org-level {
        background-color: #fafafa;
        border: 1px solid #ddd;
        border-radius: 8px;
        padding: 15px;
        margin: 10px 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🏢 ALEX CORP</div>', unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: #666;'>AI Agent Organization Dashboard - Alex Corp</h3>", unsafe_allow_html=True)
st.markdown("---")

# Sidebar navigation
st.sidebar.title("🎯 Navigation")
page = st.sidebar.radio(
    "Select View:",
    ["📊 Executive Overview", "🏢 Organization Chart", "🤖 Agent Management", "💰 Financial Dashboard", "⚙️ Operations Center"]
)

# Mock data - in production, this would come from APIs
def load_agent_data():
    return {
        "alex": {
            "name": "Alex",
            "role": "CEO & Founder",
            "status": "active",
            "kpis": {"strategic_decisions": 12, "approvals_given": 8},
            "last_active": "2026-02-14 12:30:00"
        },
        "milfred": {
            "name": "Milfred",
            "role": "Chief of Staff",
            "status": "active",
            "kpis": {"briefings_sent": 2, "escalations_handled": 5, "cross_functional_tasks": 14},
            "last_active": "2026-02-14 12:36:00"
        },
        "cco": {
            "name": "CCO",
            "role": "Chief Commerce Officer",
            "status": "pending",
            "sub_agents": ["lead_gen", "content"],
            "kpis": {"revenue_generated": 0, "leads_acquired": 0, "conversion_rate": 0},
            "budget": {"allocated": 1000, "spent": 0}
        },
        "cfo": {
            "name": "CFO",
            "role": "Chief Financial Officer",
            "status": "active",
            "sub_agents": ["trading_bot", "accounting"],
            "kpis": {"trading_pnl": 0, "total_capital": 1251, "daily_burn": 0},
            "budget": {"allocated": 1300, "deployed": 1251}
        },
        "coo": {
            "name": "COO",
            "role": "Chief Operations Officer",
            "status": "pending",
            "sub_agents": ["process", "quality"],
            "kpis": {"automations_active": 0, "process_efficiency": 0, "error_rate": 0}
        },
        "it_ai": {
            "name": "IT/AI Lead",
            "role": "Technical Infrastructure Lead",
            "status": "active",
            "sub_agents": ["security", "code", "test"],
            "kpis": {"deployments": 1, "uptime": 100, "security_incidents": 0}
        },
        "trading_bot": {
            "name": "Trading Bot Agent",
            "role": "Futures Trading Automation",
            "status": "active",
            "reports_to": "cfo",
            "kpis": {
                "capital_deployed": 1251,
                "daily_pnl": 0,
                "total_pnl": 0,
                "win_rate": 0,
                "trades_executed": 0,
                "strategy": "Momentum + Funding Arbitrage"
            },
            "tools": ["Binance API", "Python", "TA Libraries"],
            "autonomy": "Execute within strategy; stop at daily limit",
            "last_trade": None
        },
        "security": {
            "name": "Security Agent",
            "role": "Threat Monitoring & Response",
            "status": "running",
            "reports_to": "it_ai",
            "kpis": {
                "scans_completed": 1,
                "threats_detected": 0,
                "vulnerabilities_found": 0,
                "incidents": 0
            },
            "tools": ["Security scanners", "Log analyzers", "Binance API"],
            "current_task": "Security audit of trading bot code",
            "task_progress": 50
        },
        "code": {
            "name": "Code Agent",
            "role": "Development & Deployment",
            "status": "active",
            "reports_to": "it_ai",
            "kpis": {
                "deployments": 1,
                "commits": 3,
                "bugs_introduced": 0,
                "features_delivered": 1
            },
            "tools": ["GitHub", "Python", "Node.js", "Binance API"],
            "last_deployment": "2026-02-14 12:36:00"
        },
        "lead_gen": {
            "name": "Lead Generation Agent",
            "role": "Automated Prospecting",
            "status": "offline",
            "reports_to": "cco",
            "kpis": {"leads_generated": 0, "conversion_rate": 0, "cost_per_lead": 0},
            "launch_date": "2026-02-21"
        },
        "content": {
            "name": "Content Agent",
            "role": "Marketing Content Creation",
            "status": "offline",
            "reports_to": "cco",
            "kpis": {"content_pieces": 0, "engagement_rate": 0, "traffic": 0},
            "launch_date": "2026-02-21"
        },
        "process": {
            "name": "Process Automation Agent",
            "role": "Workflow Optimization",
            "status": "offline",
            "reports_to": "coo",
            "kpis": {"automations": 0, "time_saved": 0, "efficiency_gain": 0},
            "launch_date": "2026-02-21"
        },
        "quality": {
            "name": "Quality Assurance Agent",
            "role": "Testing & Monitoring",
            "status": "offline",
            "reports_to": "coo",
            "kpis": {"tests_run": 0, "bugs_found": 0, "coverage": 0},
            "launch_date": "2026-02-28"
        },
        "accounting": {
            "name": "Accounting Agent",
            "role": "Bookkeeping & Financial Tracking",
            "status": "offline",
            "reports_to": "cfo",
            "kpis": {"transactions_categorized": 0, "reports_generated": 0},
            "launch_date": "2026-02-21"
        },
        "test": {
            "name": "Test Agent",
            "role": "Validation & QA",
            "status": "offline",
            "reports_to": "it_ai",
            "kpis": {"test_coverage": 0, "tests_passed": 0},
            "launch_date": "2026-02-28"
        }
    }

agents = load_agent_data()

# Executive Overview Page
if page == "📊 Executive Overview":
    st.header("📊 Executive Overview")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="metric-box">', unsafe_allow_html=True)
        st.metric("Total Capital", "$1,251", "Trading deployed")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="metric-box">', unsafe_allow_html=True)
        st.metric("Active Agents", "3", "of 14 total")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="metric-box">', unsafe_allow_html=True)
        st.metric("Daily P&L", "$0", "No trades yet")
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="metric-box">', unsafe_allow_html=True)
        st.metric("System Health", "100%", "All systems operational")
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Active operations
    st.subheader("🟢 Active Operations")
    
    active_ops = [
        {"operation": "Futures Trading", "agent": "Trading Bot", "status": "Monitoring for signals", "time": "Running"},
        {"operation": "Security Audit", "agent": "Security Agent", "status": "Scanning trading bot code", "time": "50% complete"},
        {"operation": "Coordination", "agent": "Chief of Staff", "status": "Monitoring all systems", "time": "Active"}
    ]
    
    for op in active_ops:
        with st.container():
            col1, col2, col3, col4 = st.columns([2, 2, 3, 1])
            col1.write(f"**{op['operation']}**")
            col2.write(op['agent'])
            col3.write(op['status'])
            col4.write(f"🟢 {op['time']}")
    
    st.markdown("---")
    
    # Pending launches
    st.subheader("⏳ Pending Launches (Next 14 Days)")
    
    pending = [
        {"agent": "Lead Gen Agent", "department": "CCO", "date": "2026-02-21", "purpose": "AI Agency client acquisition"},
        {"agent": "Content Agent", "department": "CCO", "date": "2026-02-21", "purpose": "Marketing automation"},
        {"agent": "Accounting Agent", "department": "CFO", "date": "2026-02-21", "purpose": "Financial tracking"},
        {"agent": "Process Agent", "department": "COO", "date": "2026-02-21", "purpose": "N8N automation"},
        {"agent": "Quality Agent", "department": "COO", "date": "2026-02-28", "purpose": "QA & Testing"},
        {"agent": "Test Agent", "department": "IT/AI", "date": "2026-02-28", "purpose": "Validation framework"}
    ]
    
    df_pending = pd.DataFrame(pending)
    st.table(df_pending)

# Organization Chart Page
elif page == "🏢 Organization Chart":
    st.header("🏢 Interactive Organization Chart")
    
    # Level 1: Leadership
    st.subheader("👑 Leadership")
    col1, col2 = st.columns(2)
    
    with col1:
        with st.container():
            st.markdown('<div class="org-level">', unsafe_allow_html=True)
            st.markdown("**👤 ALEX**")
            st.markdown("*CEO & Founder*")
            st.markdown("<span class='status-active'>● Active</span>", unsafe_allow_html=True)
            st.markdown("- Strategic Direction\n- Final Decisions\n- Profitability Oversight")
            
            # Edit role button
            if st.button("Edit Role", key="edit_alex"):
                st.session_state.editing = "alex"
            st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        with st.container():
            st.markdown('<div class="org-level">', unsafe_allow_html=True)
            st.markdown("**🔹 MILFRED**")
            st.markdown("*Chief of Staff*")
            st.markdown("<span class='status-active'>● Active</span>", unsafe_allow_html=True)
            st.markdown("- Cross-functional Coordination\n- Agent Oversight\n- Daily Briefings")
            
            if st.button("Edit Role", key="edit_milfred"):
                st.session_state.editing = "milfred"
            st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Level 2: Executive Committee
    st.subheader("💼 Executive Committee")
    
    exec_col1, exec_col2, exec_col3, exec_col4 = st.columns(4)
    
    executives = [
        ("💰", "CFO", "Chief Financial Officer", "trading_bot, accounting", "active", "$1,251 deployed"),
        ("💼", "CCO", "Chief Commerce Officer", "lead_gen, content", "pending", "Launch: Feb 21"),
        ("⚙️", "COO", "Chief Operations Officer", "process, quality", "pending", "Launch: Feb 21"),
        ("💻", "IT/AI", "Technical Infrastructure", "security, code, test", "active", "3 agents running")
    ]
    
    cols = [exec_col1, exec_col2, exec_col3, exec_col4]
    
    for i, (icon, title, role, subagents, status, note) in enumerate(executives):
        with cols[i]:
            with st.container():
                st.markdown('<div class="org-level">', unsafe_allow_html=True)
                st.markdown(f"**{icon} {title}**")
                st.markdown(f"*{role}*")
                
                if status == "active":
                    st.markdown(f"<span class='status-active'>● Active</span>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<span class='status-pending'>● Pending</span>", unsafe_allow_html=True)
                
                st.markdown(f"**Sub-agents:**\n{subagents}")
                st.markdown(f"*{note}*")
                
                if st.button("Manage", key=f"manage_{title.lower()}"):
                    st.session_state.selected_dept = title
                st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Level 3: Sub-agents
    st.subheader("🤖 Sub-Agents")
    
    # Group by department
    depts = {
        "CFO": ["trading_bot", "accounting"],
        "CCO": ["lead_gen", "content"],
        "COO": ["process", "quality"],
        "IT/AI": ["security", "code", "test"]
    }
    
    for dept, agent_list in depts.items():
        st.markdown(f"**{dept} Department**")
        cols = st.columns(len(agent_list))
        
        for i, agent_id in enumerate(agent_list):
            agent = agents.get(agent_id, {})
            with cols[i]:
                with st.container():
                    st.markdown('<div class="agent-card">', unsafe_allow_html=True)
                    
                    status = agent.get("status", "offline")
                    status_class = f"status-{status}"
                    
                    st.markdown(f"**{agent.get('name', agent_id)}**")
                    st.markdown(f"*{agent.get('role', '')}*")
                    st.markdown(f"<span class='{status_class}'>● {status.upper()}</span>", unsafe_allow_html=True)
                    
                    # Show key KPI
                    kpis = agent.get("kpis", {})
                    if kpis:
                        st.markdown("**Key Metrics:**")
                        for k, v in list(kpis.items())[:2]:
                            st.markdown(f"- {k}: {v}")
                    
                    if st.button("View Details", key=f"view_{agent_id}"):
                        st.session_state.selected_agent = agent_id
                    
                    st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("")

# Agent Management Page
elif page == "🤖 Agent Management":
    st.header("🤖 Agent Management")
    
    # Agent selector
    agent_names = {k: v.get("name", k) for k, v in agents.items()}
    selected = st.selectbox("Select Agent to Manage:", list(agent_names.keys()), format_func=lambda x: agent_names[x])
    
    if selected:
        agent = agents[selected]
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader(f"{agent.get('name', selected)}")
            st.markdown(f"**Role:** {agent.get('role', 'N/A')}")
            st.markdown(f"**Status:** {agent.get('status', 'unknown').upper()}")
            st.markdown(f"**Reports to:** {agent.get('reports_to', 'N/A')}")
            
            # Editable responsibilities
            st.markdown("**Responsibilities:**")
            current_resp = "\n".join([
                "- Execute trades within strategy",
                "- Monitor funding rates",
                "- Manage risk (auto-stops)",
                "- Report daily P&L"
            ]) if selected == "trading_bot" else "- " + "\n- ".join(agent.get("tools", ["Standard operations"]))
            
            responsibilities = st.text_area("Edit Responsibilities:", value=current_resp, height=100)
            
            # Autonomy level
            st.markdown("**Decision Authority:**")
            autonomy = st.slider("Autonomy Level (%):", 0, 100, 80 if selected == "trading_bot" else 50)
            st.markdown(f"*Current: {autonomy}% autonomous, {100-autonomy}% requires approval*")
        
        with col2:
            st.markdown("### KPIs")
            kpis = agent.get("kpis", {})
            
            for kpi_name, kpi_value in kpis.items():
                st.metric(kpi_name.replace("_", " ").title(), kpi_value)
            
            st.markdown("### Tools")
            for tool in agent.get("tools", ["N/A"]):
                st.markdown(f"- {tool}")
            
            st.markdown("### Budget")
            budget = agent.get("budget", {})
            if budget:
                allocated = budget.get("allocated", 0)
                spent = budget.get("spent", budget.get("deployed", 0))
                remaining = allocated - spent
                
                st.progress(spent / allocated if allocated > 0 else 0)
                st.markdown(f"${spent} / ${allocated}")
                st.markdown(f"Remaining: ${remaining}")
        
        # Actions
        st.markdown("---")
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            if st.button("🚀 Start Agent"):
                st.success(f"Starting {agent.get('name', selected)}...")
        
        with col2:
            if st.button("⏸️ Pause Agent"):
                st.warning(f"Pausing {agent.get('name', selected)}...")
        
        with col3:
            if st.button("🔄 Restart Agent"):
                st.info(f"Restarting {agent.get('name', selected)}...")
        
        with col4:
            if st.button("🛑 Stop Agent"):
                st.error(f"Stopping {agent.get('name', selected)}...")
        
        # Save changes
        st.markdown("---")
        if st.button("💾 Save Changes", type="primary"):
            st.success("Changes saved to agent configuration!")

# Financial Dashboard Page
elif page == "💰 Financial Dashboard":
    st.header("💰 Financial Dashboard")
    
    # Trading metrics
    st.subheader("📈 Trading Performance")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Capital Deployed", "$1,251", "Futures wallet")
    
    with col2:
        st.metric("Daily P&L", "$0.00", "No trades yet")
    
    with col3:
        st.metric("Total P&L", "$0.00", "Since launch")
    
    with col4:
        st.metric("Win Rate", "0%", "0 wins / 0 losses")
    
    st.markdown("---")
    
    # Live trading status
    st.subheader("🤖 Trading Bot Status")
    
    trading_bot = agents.get("trading_bot", {})
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"**Strategy:** {trading_bot.get('kpis', {}).get('strategy', 'N/A')}")
        st.markdown(f"**Status:** <span class='status-active'>● ACTIVE</span>", unsafe_allow_html=True)
        st.markdown(f"**Leverage:** 3x")
        st.markdown(f"**Risk Limit:** 10% daily max ($130)")
        st.markdown(f"**Last Trade:** {trading_bot.get('last_trade') or 'No trades yet'}")
        
        st.markdown("**Current Positions:**")
        st.info("No active positions - monitoring for entry signals")
    
    with col2:
        st.markdown("### Quick Actions")
        if st.button("📊 Check Status"):
            st.info("Running: python3 trader_status.py")
        
        if st.button("📜 View Logs"):
            st.info("Showing last 50 log lines...")
        
        if st.button("⚙️ Modify Strategy"):
            st.warning("Edit enhanced_trader.py to modify")
        
        if st.button("🛑 Emergency Stop"):
            st.error("Sending kill signal to bot...")
    
    st.markdown("---")
    
    # Budget allocation
    st.subheader("💵 Budget Allocation")
    
    budget_data = {
        "Department": ["CFO (Trading)", "CCO (Marketing)", "COO (Operations)", "IT/AI (Infrastructure)"],
        "Allocated": [1300, 1000, 500, 300],
        "Spent": [1251, 0, 0, 0],
        "Remaining": [49, 1000, 500, 300]
    }
    
    df_budget = pd.DataFrame(budget_data)
    st.table(df_budget)
    
    # P&L Chart placeholder
    st.subheader("📊 P&L Over Time")
    st.info("Chart will populate after first trades. Check back in 24-48 hours.")

# Operations Center Page
elif page == "⚙️ Operations Center":
    st.header("⚙️ Operations Center")
    
    # System health
    st.subheader("🖥️ System Health")
    
    systems = [
        {"name": "OpenClaw Gateway", "status": "🟢 Online", "latency": "9ms", "uptime": "99.9%"},
        {"name": "Trading Bot", "status": "🟢 Running", "pid": "8968", "uptime": "15 min"},
        {"name": "Antfarm Dashboard", "status": "🟢 Online", "port": "3333", "uptime": "2+ hours"},
        {"name": "N8N", "status": "🟢 Online", "url": "alexbrunner.app.n8n.cloud", "uptime": "Unknown"},
        {"name": "Binance API", "status": "🟢 Connected", "latency": "120ms", "rate_limit": "1200/min"}
    ]
    
    df_systems = pd.DataFrame(systems)
    st.table(df_systems)
    
    st.markdown("---")
    
    # Communication log
    st.subheader("📨 Recent Communications")
    
    comms = [
        {"time": "12:36", "from": "Trading Bot", "to": "CFO", "message": "Bot started, capital: $1,251", "type": "Info"},
        {"time": "12:36", "from": "IT/AI", "to": "All", "message": "Security audit initiated", "type": "Info"},
        {"time": "12:30", "from": "Milfred", "to": "Alex", "message": "Trading bot deployed successfully", "type": "Success"},
        {"time": "12:15", "from": "System", "to": "Milfred", "message": "Antfarm workflows installed", "type": "Info"},
        {"time": "11:45", "from": "Trading Bot", "to": "Alex", "message": "Security audit started (Run 9567f253)", "type": "Info"}
    ]
    
    df_comms = pd.DataFrame(comms)
    st.table(df_comms)
    
    st.markdown("---")
    
    # Task queue
    st.subheader("📋 Task Queue")
    
    tasks = [
        {"task": "Monitor BTC funding rates", "assigned_to": "Trading Bot", "priority": "High", "status": "In Progress"},
        {"task": "Complete security audit", "assigned_to": "Security Agent", "priority": "High", "status": "50% Complete"},
        {"task": "Deploy Lead Gen Agent", "assigned_to": "IT/AI", "priority": "Medium", "status": "Scheduled Feb 21"},
        {"task": "Create N8N dashboard", "assigned_to": "Milfred", "priority": "Medium", "status": "In Progress"},
        {"task": "Prepare agency launch", "assigned_to": "CCO", "priority": "Medium", "status": "Scheduled Feb 21"}
    ]
    
    df_tasks = pd.DataFrame(tasks)
    st.table(df_tasks)
    
    st.markdown("---")
    
    # Alerts and notifications
    st.subheader("🚨 Active Alerts")
    
    st.success("✅ No active alerts - all systems operational")
    
    st.info("ℹ️ Daily briefing scheduled for tomorrow 8:00 AM")

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #666;'>Alex Corp AI Organization Dashboard v1.0 | Built with Streamlit</p>", unsafe_allow_html=True)
