# Mission Control Dashboard - Alex & Milfred HQ
# Streamlit-based collaborative workspace

import streamlit as st
import sqlite3
import json
from datetime import datetime, timedelta
from pathlib import Path
import pandas as pd

# Page config must be first
st.set_page_config(
    page_title="Mission Control | Alex & Milfred",
    page_icon="🎯",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark theme CSS
st.markdown("""
<style>
    /* Dark theme base */
    .stApp {
        background-color: #0d1117;
        color: #c9d1d9;
    }
    
    /* Sidebar */
    .css-1d391kg {
        background-color: #161b22;
    }
    
    /* Cards */
    .stCard {
        background-color: #161b22;
        border: 1px solid #30363d;
        border-radius: 8px;
        padding: 16px;
        margin-bottom: 16px;
    }
    
    /* Headers */
    h1, h2, h3 {
        color: #f0f6fc;
    }
    
    /* Buttons */
    .stButton>button {
        background-color: #238636;
        color: white;
        border: none;
        border-radius: 6px;
    }
    
    .stButton>button:hover {
        background-color: #2ea043;
    }
    
    /* Input fields */
    .stTextInput>div>div>input {
        background-color: #21262d;
        color: #c9d1d9;
        border: 1px solid #30363d;
    }
    
    /* Selectbox */
    .stSelectbox>div>div>div {
        background-color: #21262d;
        color: #c9d1d9;
    }
    
    /* Kanban columns */
    .kanban-column {
        background-color: #161b22;
        border-radius: 8px;
        padding: 12px;
        min-height: 400px;
    }
    
    .kanban-card {
        background-color: #21262d;
        border: 1px solid #30363d;
        border-radius: 6px;
        padding: 12px;
        margin-bottom: 8px;
        cursor: pointer;
    }
    
    .kanban-card:hover {
        border-color: #58a6ff;
    }
    
    /* Status badges */
    .badge {
        display: inline-block;
        padding: 2px 8px;
        border-radius: 12px;
        font-size: 12px;
        font-weight: 600;
    }
    
    .badge-todo { background-color: #3fb950; color: white; }
    .badge-progress { background-color: #a371f7; color: white; }
    .badge-review { background-color: #d29922; color: white; }
    .badge-done { background-color: #8b949e; color: white; }
    
    /* Calendar */
    .calendar-day {
        background-color: #161b22;
        border: 1px solid #30363d;
        min-height: 100px;
        padding: 8px;
    }
    
    .calendar-today {
        border-color: #58a6ff;
        background-color: #1c2128;
    }
</style>
""", unsafe_allow_html=True)

# Initialize database
def init_db():
    db_path = Path.home() / '.openclaw' / 'mission_control.db'
    db_path.parent.mkdir(parents=True, exist_ok=True)
    
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    
    # Tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'todo',
            priority TEXT DEFAULT 'medium',
            assignee TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            due_date DATE,
            tags TEXT
        )
    ''')
    
    # Approvals table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS approvals (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'pending',
            requested_by TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            priority TEXT DEFAULT 'medium',
            category TEXT
        )
    ''')
    
    # Projects table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            status TEXT DEFAULT 'active',
            progress INTEGER DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            target_date DATE,
            owner TEXT
        )
    ''')
    
    # Memory vault table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS memory_vault (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            category TEXT,
            key TEXT NOT NULL,
            value TEXT,
            notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Calendar events
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS calendar_events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            date DATE,
            time TIME,
            duration INTEGER,
            category TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    conn.commit()
    conn.close()

init_db()

def get_db():
    db_path = Path.home() / '.openclaw' / 'mission_control.db'
    return sqlite3.connect(str(db_path))

# Sidebar navigation
st.sidebar.markdown("# 🎯 Mission Control")
st.sidebar.markdown("*Alex & Milfred HQ*")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigate",
    ["📋 Tasks", "✅ Approvals", "📅 Calendar", "🎯 Projects", "🔐 Memory", "⚖️ Council", "📊 Dashboard"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("**Quick Stats**")

# Get stats
try:
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status != 'done'")
    pending_tasks = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM approvals WHERE status = 'pending'")
    pending_approvals = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM projects WHERE status = 'active'")
    active_projects = cursor.fetchone()[0]
    
    conn.close()
    
    st.sidebar.metric("Pending Tasks", pending_tasks)
    st.sidebar.metric("Need Approval", pending_approvals)
    st.sidebar.metric("Active Projects", active_projects)
except:
    st.sidebar.metric("Pending Tasks", 0)
    st.sidebar.metric("Need Approval", 0)
    st.sidebar.metric("Active Projects", 0)

# Main content based on page selection
if page == "📋 Tasks":
    st.markdown("# 📋 Task Board")
    st.markdown("Manage all tasks in Kanban view")
    
    # Add new task
    with st.expander("➕ Add New Task", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            task_title = st.text_input("Task Title")
            task_priority = st.selectbox("Priority", ["low", "medium", "high", "urgent"])
        with col2:
            task_assignee = st.selectbox("Assignee", ["Alex", "Milfred"])
            task_due = st.date_input("Due Date", min_value=datetime.today())
        task_desc = st.text_area("Description")
        
        if st.button("Create Task", type="primary"):
            if task_title:
                conn = get_db()
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO tasks (title, description, status, priority, assignee, due_date)
                    VALUES (?, ?, 'todo', ?, ?, ?)
                ''', (task_title, task_desc, task_priority, task_assignee, task_due))
                conn.commit()
                conn.close()
                st.success("Task created!")
                st.rerun()
    
    st.markdown("---")
    
    # Kanban board
    col1, col2, col3, col4 = st.columns(4)
    
    # Fetch tasks
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT * FROM tasks WHERE status = 'todo' ORDER BY priority DESC")
    todo_tasks = cursor.fetchall()
    
    cursor.execute("SELECT * FROM tasks WHERE status = 'in_progress' ORDER BY priority DESC")
    progress_tasks = cursor.fetchall()
    
    cursor.execute("SELECT * FROM tasks WHERE status = 'review' ORDER BY priority DESC")
    review_tasks = cursor.fetchall()
    
    cursor.execute("SELECT * FROM tasks WHERE status = 'done' ORDER BY updated_at DESC LIMIT 10")
    done_tasks = cursor.fetchall()
    
    conn.close()
    
    # To Do column
    with col1:
        st.markdown("### 🟢 To Do")
        st.markdown(f"*{len(todo_tasks)} tasks*")
        for task in todo_tasks:
            with st.container():
                st.markdown(f"""
                <div class='kanban-card'>
                    <strong>{task[1]}</strong><br>
                    <small>👤 {task[5]} | 📅 {task[8]}</small><br>
                    <span class='badge badge-{task[4]}'>{task[4].upper()}</span>
                </div>
                """, unsafe_allow_html=True)
                
                col_a, col_b = st.columns(2)
                with col_a:
                    if st.button("▶️ Start", key=f"start_{task[0]}"):
                        conn = get_db()
                        cursor = conn.cursor()
                        cursor.execute("UPDATE tasks SET status = 'in_progress' WHERE id = ?", (task[0],))
                        conn.commit()
                        conn.close()
                        st.rerun()
    
    # In Progress column
    with col2:
        st.markdown("### 🟣 In Progress")
        st.markdown(f"*{len(progress_tasks)} tasks*")
        for task in progress_tasks:
            with st.container():
                st.markdown(f"""
                <div class='kanban-card'>
                    <strong>{task[1]}</strong><br>
                    <small>👤 {task[5]}</small><br>
                    <span class='badge badge-{task[4]}'>{task[4].upper()}</span>
                </div>
                """, unsafe_allow_html=True)
                
                col_a, col_b = st.columns(2)
                with col_a:
                    if st.button("👀 Review", key=f"review_{task[0]}"):
                        conn = get_db()
                        cursor = conn.cursor()
                        cursor.execute("UPDATE tasks SET status = 'review' WHERE id = ?", (task[0],))
                        conn.commit()
                        conn.close()
                        st.rerun()
    
    # Review column
    with col3:
        st.markdown("### 🟡 Review")
        st.markdown(f"*{len(review_tasks)} tasks*")
        for task in review_tasks:
            with st.container():
                st.markdown(f"""
                <div class='kanban-card'>
                    <strong>{task[1]}</strong><br>
                    <small>👤 {task[5]}</small><br>
                    <span class='badge badge-{task[4]}'>{task[4].upper()}</span>
                </div>
                """, unsafe_allow_html=True)
                
                if st.button("✅ Done", key=f"done_{task[0]}"):
                    conn = get_db()
                    cursor = conn.cursor()
                    cursor.execute("UPDATE tasks SET status = 'done' WHERE id = ?", (task[0],))
                    conn.commit()
                    conn.close()
                    st.rerun()
    
    # Done column
    with col4:
        st.markdown("### ✅ Done")
        st.markdown(f"*{len(done_tasks)} recent*")
        for task in done_tasks:
            st.markdown(f"""
            <div class='kanban-card' style='opacity: 0.6;'>
                <strong>{task[1]}</strong><br>
                <small>Completed</small>
            </div>
            """, unsafe_allow_html=True)

elif page == "✅ Approvals":
    st.markdown("# ✅ Approvals")
    st.markdown("Items waiting for your decision")
    
    # Add new approval request
    with st.expander("➕ Request Approval", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            approval_title = st.text_input("Approval Title")
            approval_category = st.selectbox("Category", ["Business", "Technical", "Financial", "Strategy", "Other"])
        with col2:
            approval_priority = st.selectbox("Priority", ["low", "medium", "high", "urgent"])
        approval_desc = st.text_area("Description / Context")
        
        if st.button("Submit for Approval", type="primary"):
            if approval_title:
                conn = get_db()
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO approvals (title, description, status, requested_by, priority, category)
                    VALUES (?, ?, 'pending', 'Milfred', ?, ?)
                ''', (approval_title, approval_desc, approval_priority, approval_category))
                conn.commit()
                conn.close()
                st.success("Approval requested!")
                st.rerun()
    
    st.markdown("---")
    
    # List pending approvals
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM approvals WHERE status = 'pending' ORDER BY priority DESC, created_at DESC")
    approvals = cursor.fetchall()
    conn.close()
    
    if not approvals:
        st.info("No pending approvals! 🎉")
    else:
        st.markdown(f"### {len(approvals)} Pending Approvals")
        
        for approval in approvals:
            with st.container():
                col1, col2, col3 = st.columns([3, 1, 1])
                
                with col1:
                    st.markdown(f"""
                    <div class='stCard'>
                        <h4>{approval[1]}</h4>
                        <p>{approval[2]}</p>
                        <small>📁 {approval[7]} | 🟡 {approval[6].upper()} | 📅 {approval[4][:10]}</small>
                    </div>
                    """, unsafe_allow_html=True)
                
                with col2:
                    if st.button("✅ Approve", key=f"approve_{approval[0]}"):
                        conn = get_db()
                        cursor = conn.cursor()
                        cursor.execute("UPDATE approvals SET status = 'approved' WHERE id = ?", (approval[0],))
                        conn.commit()
                        conn.close()
                        st.success("Approved!")
                        st.rerun()
                
                with col3:
                    if st.button("❌ Reject", key=f"reject_{approval[0]}"):
                        conn = get_db()
                        cursor = conn.cursor()
                        cursor.execute("UPDATE approvals SET status = 'rejected' WHERE id = ?", (approval[0],))
                        conn.commit()
                        conn.close()
                        st.rerun()

elif page == "📅 Calendar":
    st.markdown("# 📅 Calendar")
    st.markdown("Weekly view with priorities and deadlines")
    
    # Add event
    with st.expander("➕ Add Event", expanded=False):
        col1, col2, col3 = st.columns(3)
        with col1:
            event_title = st.text_input("Event Title")
            event_date = st.date_input("Date")
        with col2:
            event_time = st.time_input("Time")
            event_duration = st.number_input("Duration (min)", min_value=15, max_value=480, value=60)
        with col3:
            event_category = st.selectbox("Category", ["Meeting", "Work Block", "Deadline", "Personal", "Call"])
        event_desc = st.text_area("Description")
        
        if st.button("Add Event", type="primary"):
            if event_title:
                conn = get_db()
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO calendar_events (title, description, date, time, duration, category)
                    VALUES (?, ?, ?, ?, ?, ?)
                ''', (event_title, event_desc, event_date, event_time.strftime('%H:%M'), event_duration, event_category))
                conn.commit()
                conn.close()
                st.success("Event added!")
                st.rerun()
    
    st.markdown("---")
    
    # Show calendar view (simplified weekly)
    today = datetime.today()
    week_start = today - timedelta(days=today.weekday())
    
    days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
    
    # Fetch events for this week
    conn = get_db()
    cursor = conn.cursor()
    
    week_events = {}
    for i in range(7):
        date = (week_start + timedelta(days=i)).strftime('%Y-%m-%d')
        cursor.execute("SELECT * FROM calendar_events WHERE date = ? ORDER BY time", (date,))
        week_events[i] = cursor.fetchall()
    
    conn.close()
    
    # Display weekly grid
    cols = st.columns(7)
    for i, col in enumerate(cols):
        with col:
            date = week_start + timedelta(days=i)
            is_today = date.date() == today.date()
            
            header_style = "background-color: #1c2128; border: 2px solid #58a6ff;" if is_today else ""
            
            st.markdown(f"""
            <div style='{header_style} padding: 8px; border-radius: 6px; text-align: center;'>
                <strong>{days[i]}</strong><br>
                <small>{date.strftime('%b %d')}</small>
            </div>
            """, unsafe_allow_html=True)
            
            # Events for this day
            for event in week_events.get(i, []):
                st.markdown(f"""
                <div style='background-color: #21262d; border-left: 3px solid #58a6ff; padding: 8px; margin: 4px 0; border-radius: 4px;'>
                    <small><strong>{event[4]}</strong></small><br>
                    {event[1]}<br>
                    <small>{event[7]}</small>
                </div>
                """, unsafe_allow_html=True)

elif page == "🎯 Projects":
    st.markdown("# 🎯 Projects")
    st.markdown("Yearly goals and project tracking")
    
    # Add project
    with st.expander("➕ Add Project", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            project_name = st.text_input("Project Name")
            project_owner = st.selectbox("Owner", ["Alex", "Milfred"])
        with col2:
            project_target = st.date_input("Target Date")
            project_status = st.selectbox("Status", ["active", "planning", "on_hold", "completed"])
        project_desc = st.text_area("Description / Goals")
        
        if st.button("Create Project", type="primary"):
            if project_name:
                conn = get_db()
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO projects (name, description, status, target_date, owner)
                    VALUES (?, ?, ?, ?, ?)
                ''', (project_name, project_desc, project_status, project_target, project_owner))
                conn.commit()
                conn.close()
                st.success("Project created!")
                st.rerun()
    
    st.markdown("---")
    
    # List projects
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM projects ORDER BY status, target_date")
    projects = cursor.fetchall()
    conn.close()
    
    for project in projects:
        col1, col2 = st.columns([3, 1])
        
        with col1:
            status_color = "#238636" if project[4] == "active" else "#8b949e"
            st.markdown(f"""
            <div class='stCard'>
                <h4>{project[1]}</h4>
                <p>{project[2]}</p>
                <small>👤 {project[7]} | 📅 Target: {project[6]} | </small>
                <span style='color: {status_color}; font-weight: bold;'>{project[4].upper()}</span>
            </div>
            """, unsafe_allow_html=True)
        
        with col2:
            st.progress(project[5] / 100, text=f"{project[5]}%")
            new_progress = st.slider("Update Progress", 0, 100, project[5], key=f"prog_{project[0]}")
            if new_progress != project[5]:
                conn = get_db()
                cursor = conn.cursor()
                cursor.execute("UPDATE projects SET progress = ? WHERE id = ?", (new_progress, project[0]))
                conn.commit()
                conn.close()

elif page == "🔐 Memory":
    st.markdown("# 🔐 Memory Vault")
    st.markdown("Secure storage for IDs, credentials, and important info")
    
    # Add memory
    with st.expander("➕ Add to Vault", expanded=False):
        col1, col2 = st.columns(2)
        with col1:
            mem_category = st.selectbox("Category", ["API Keys", "Passwords", "Account Info", "Business IDs", "Personal", "Other"])
            mem_key = st.text_input("Key/Name")
        with col2:
            mem_value = st.text_input("Value", type="password")
        mem_notes = st.text_area("Notes")
        
        if st.button("Save to Vault", type="primary"):
            if mem_key and mem_value:
                conn = get_db()
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO memory_vault (category, key, value, notes)
                    VALUES (?, ?, ?, ?)
                ''', (mem_category, mem_key, mem_value, mem_notes))
                conn.commit()
                conn.close()
                st.success("Saved securely!")
                st.rerun()
    
    st.markdown("---")
    
    # Display vault by category
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT DISTINCT category FROM memory_vault ORDER BY category")
    categories = cursor.fetchall()
    
    for cat in categories:
        category = cat[0]
        cursor.execute("SELECT * FROM memory_vault WHERE category = ? ORDER BY key", (category,))
        items = cursor.fetchall()
        
        with st.expander(f"📁 {category} ({len(items)} items)", expanded=False):
            for item in items:
                col1, col2, col3 = st.columns([2, 2, 1])
                with col1:
                    st.markdown(f"**{item[3]}**")
                with col2:
                    # Mask the value
                    masked = "•" * len(item[4]) if item[4] else ""
                    st.markdown(f"<code>{masked}</code>", unsafe_allow_html=True)
                with col3:
                    if st.button("👁️ Show", key=f"show_{item[0]}"):
                        st.code(item[4])
                if item[5]:
                    st.markdown(f"<small>📝 {item[5]}</small>", unsafe_allow_html=True)
    
    conn.close()

elif page == "⚖️ Council":
    st.markdown("# ⚖️ LLM Council")
    st.markdown("Multi-model analysis for critical decisions")
    
    st.info("🔗 LLM Council is installed and running at: http://localhost:8000")
    
    st.markdown("### When to Use Council:")
    st.markdown("""
    - Strategic business decisions ($10K+ impact)
    - Complex technical architecture choices
    - Market entry/expansion decisions
    - Competitive strategy
    - Product pivots
    """)
    
    st.markdown("### How It Works:")
    st.markdown("""
    1. Submit query to 4+ LLMs simultaneously
    2. Models review and rank each other's responses
    3. Chairman synthesizes final recommendation
    4. Cost: ~$1-2 per query
    """)
    
    st.markdown("### Pending Council Queries:")
    st.markdown("- Review best business idea (Security tool vs Mini Mac)")
    
    if st.button("Launch LLM Council", type="primary"):
        st.markdown("[Open Council](http://localhost:8000)")

elif page == "📊 Dashboard":
    st.markdown("# 📊 Mission Control Dashboard")
    st.markdown("Overview of all systems")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM tasks WHERE status != 'done'")
    pending = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM approvals WHERE status = 'pending'")
    approvals = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM projects WHERE status = 'active'")
    projects = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM memory_vault")
    memories = cursor.fetchone()[0]
    
    conn.close()
    
    with col1:
        st.metric("Pending Tasks", pending, delta="Active")
    with col2:
        st.metric("Need Approval", approvals, delta="Pending")
    with col3:
        st.metric("Active Projects", projects, delta="Ongoing")
    with col4:
        st.metric("Memory Items", memories, delta="Stored")
    
    st.markdown("---")
    
    # Recent activity
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 🔔 Recent Tasks")
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT title, status, assignee FROM tasks ORDER BY updated_at DESC LIMIT 5")
        recent = cursor.fetchall()
        conn.close()
        
        for task in recent:
            status_icon = "🟢" if task[1] == "todo" else "🟣" if task[1] == "in_progress" else "✅"
            st.markdown(f"{status_icon} **{task[0]}** - {task[2]}")
    
    with col2:
        st.markdown("### ⏰ Upcoming Deadlines")
        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT title, due_date FROM tasks WHERE status != 'done' AND due_date IS NOT NULL ORDER BY due_date LIMIT 5")
        deadlines = cursor.fetchall()
        conn.close()
        
        for task in deadlines:
            st.markdown(f"📅 **{task[0]}** - {task[1]}")

# Footer
st.markdown("---")
st.markdown("<center><small>Mission Control v1.0 | Built by Milfred for Alex 🤝</small></center>", unsafe_allow_html=True)
