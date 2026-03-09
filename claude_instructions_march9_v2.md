# CLAUDE INSTRUCTIONS - Dashboard Improvements

## ✅ COMPLETED
- Visual distinction between tasks and subtasks (bold vs italic)

## ❌ STILL NOT WORKING - Fix These:

### 1. Timeline Duration Bars Not Showing
**Problem:** Can't visually see how long a task lasts

**Root Cause:** Missing end date field for calculation

**Fix Required:**
- Add "End Date" or "Due Date" column to task table
- Make it editable inline (date picker)
- Calculate timeline bar width: (end_date - start_date)
- If no end date, show placeholder or prompt user
- Bar should show proportional duration

**Example:**
```
| Task | Start | End Date | Timeline          |
|------|-------|----------|-------------------|
| Task A | Mar 1 | Mar 10   | [██████████]     | <- 10 days
| Subtask| Mar 1 | Mar 5    |   [█████]        | <- 5 days
```

---

### 2. Column Resize Not Working
**Problem:** Can't adjust column sizes

**Fix Required:**
- Make columns resizable by dragging headers
- OR provide preset size options (compact/normal/wide)
- Minimum widths: Task Name (200px), Date (100px), Timeline (250px)
- Save user preference to localStorage

---

### 3. Antfarm Panel - Complete Redesign
**Current:** Called "Workflows", almost empty, only shows security audit

**New Name:** "Agent Management Overview"

**Required Features:**

#### A. Agent Status Dashboard
Show all agents with:
- Agent name + icon
- Current status: Active / Idle / Offline
- What they're working on RIGHT NOW
- Next queued task
- Progress percentage

#### B. Agent List View
```
┌─────────────────────────────────────────────────────┐
│ AGENT MANAGEMENT OVERVIEW                           │
├─────────────────────────────────────────────────────┤
│ Claude      🟢 Active   Fixing timeline bug   75%   │
│ Lara        🟡 Idle     Next: Instagram post  --    │
│ Gordon      🟢 Active   Monitoring trades     --    │
│ Ernst       🔴 Offline  Last: Security audit  --    │
└─────────────────────────────────────────────────────┘
```

#### C. Task Queue Per Agent
- Show pending tasks for each agent
- Allow drag-drop to reorder
- Priority levels: High / Medium / Low

#### D. Management Controls
- [Assign Task] button for each agent
- [Pause] / [Resume] agent
- [Reassign Task] move task to different agent
- Priority adjustment dropdown

#### E. Real Antfarm Integration
- Show actual workflow runs from Antfarm
- bug-fix, feature-dev, security-audit status
- Which agent is running which step

---

## INSTRUCTION SUMMARY FOR CLAUDE

Fix in this order:
1. **Add End Date field** → timeline bars show duration
2. **Make columns resizable** → user can adjust sizes
3. **Redesign Workflows panel** → rename to "Agent Management Overview"
   - Show all agents and current work
   - Task queue per agent
   - Management controls (assign, pause, priority)
   - Real Antfarm workflow status

Test each fix before moving to next.
Report back when each is complete.
