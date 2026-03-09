# DETAILED INSTRUCTIONS FOR CLAUDE - MARCH 9, 2026

## OVERVIEW
Three separate fixes needed. Complete each fully before moving to next.

---

## FIX #1: PROJECTS PANEL - Add End Date for Timeline Bars

### Current Problem
- Timeline column shows bars but they don't represent actual duration
- Users can't see how long a task lasts visually
- Missing end date field to calculate duration

### Required Implementation

#### Step 1: Add End Date Column
**Location:** Project task table (renderTaskList function)

**Changes:**
- Add new column header: "End Date" (between "Assigned To" and "Timeline")
- Add editable date input for each task row
- Use HTML5 date picker: `<input type="date">`
- Store value in task.end_date field

**Column Order:**
```
| Task Name | Status | Assigned | Target Date | END DATE | Timeline | Actions |
```

#### Step 2: Calculate Timeline Bar from Dates
**Current:** Bars don't show duration
**New:** Bar width = (end_date - start_date) in days

**Logic:**
```javascript
const startDate = task.start_date || task.created_at || today;
const endDate = task.end_date || task.target_date;
const durationDays = (endDate - startDate) / (1000 * 60 * 60 * 24);
const barWidth = Math.max(20, durationDays * 5); // 5px per day, minimum 20px
```

**Visual:**
- Short tasks (1-2 days): narrow bar
- Long tasks (1-2 weeks): wide bar
- No end date: show placeholder "Add end date" or dotted outline

#### Step 3: Update CSS for Timeline Column
- Increase timeline column width to 300px
- Bar height: 12px
- Bar colors by status: gray (todo), blue (in progress), green (done), red (overdue)

### Acceptance Criteria
- [ ] End Date column visible and editable
- [ ] Timeline bars show proportional duration
- [ ] Tasks without end date show placeholder
- [ ] Bars update when date changes

---

## FIX #2: PROJECTS PANEL - Resizable Columns

### Current Problem
- Column widths are fixed
- Timeline too narrow, Date too wide
- Users can't adjust to their preference

### Required Implementation

#### Option A: Drag-to-Resize (Preferred)
**Implementation:**
- Add resize handle on column headers
- User drags to adjust width
- Minimum widths enforced:
  - Task Name: 150px
  - Status: 80px
  - Assigned: 100px
  - Target Date: 100px
  - End Date: 100px
  - Timeline: 200px (can expand to 400px)
  - Actions: 80px

**Save Preference:**
- Store column widths in localStorage
- Apply on page load

#### Option B: Preset Size Buttons
If drag is too complex:
- Add buttons: [Compact] [Normal] [Wide]
- Compact: narrow columns, more rows visible
- Normal: balanced (current)
- Wide: expanded timeline, comfortable reading

### CSS Changes
```css
.task-table th {
  resize: horizontal;
  overflow: auto;
  min-width: var(--col-min-width);
}

.task-th-timeline {
  min-width: 200px;
  width: 300px; /* default */
}
```

### Acceptance Criteria
- [ ] User can resize columns
- [ ] Preferences saved and restored
- [ ] Minimum widths enforced
- [ ] Works on different screen sizes

---

## FIX #3: WORKFLOWS PANEL - Redesign as Agent Management Overview

### Current Problem
- Panel called "Workflows" (under AI menu)
- Almost empty, only shows security audit
- No visibility into what agents are doing
- Can't manage agent tasks or priorities

### New Design: "Agent Management Overview"

#### Section A: Rename and Reposition
**Current:** AI → Workflows
**New:** AI → Agent Management Overview

#### Section B: Agent Status Dashboard
**Show all 6 agents:**
1. Milfred (Chief of Staff)
2. Claude (Development)
3. Lara (Content)
4. Gordon (Trading)
5. Ernst (Security)
6. Eva (Executive)

**For each agent display:**
```
┌────────────────────────────────────────────────────────────┐
│ 🤖 Claude                                          [Assign] │
│ Status: 🟢 Active                                          │
│ Current: Fixing timeline duration bars              [75%]  │
│ Next: Implement column resizing                            │
│ Queue: 3 tasks (1 high priority)                           │
└────────────────────────────────────────────────────────────┘
```

**Status indicators:**
- 🟢 Active: Currently working on task
- 🟡 Idle: Available, no current task
- 🔴 Offline: Agent not running
- ⏸️ Paused: Manually paused by user

#### Section C: Task Queue Per Agent
**Expandable section for each agent:**
```
▼ Claude's Task Queue (3 tasks)
  ┌─────────────────────────────────────────────────────┐
│ Priority │ Task                          │ Status   │
│ 🔴 High  │ Fix timeline duration         │ Active   │
│ 🟡 Med   │ Add column resizing           │ Pending  │
│ 🟢 Low   │ Update documentation          │ Pending  │
└─────────────────────────────────────────────────────┘
[Add Task] [Reorder] [Reassign]
```

**Features:**
- Drag to reorder tasks
- Click priority to change (High/Med/Low)
- Reassign button: move task to different agent
- Delete button: remove task from queue

#### Section D: Management Controls
**Global Controls:**
- [+ Create Task] - Add new task to agent queue
- [Auto-Assign] - Let system assign based on workload
- [Pause All] / [Resume All]

**Per-Agent Controls:**
- [Assign Task] - Add specific task
- [Pause] / [Resume] - Stop/start agent
- [View Logs] - See agent activity
- [Configure] - Agent settings

#### Section E: Antfarm Workflows Integration
**Show real workflow runs:**
```
┌────────────────────────────────────────────────────────────┐
│ 🐜 Antfarm Workflows                                       │
├────────────────────────────────────────────────────────────┤
│ feature-dev    │ Running  │ Step 3/7: implement │ Claude  │
│ bug-fix        │ Done     │ Completed 2h ago    │ Gordon  │
│ security-audit │ Failed   │ Step 5: verify      │ Ernst   │
└────────────────────────────────────────────────────────────┘
[Start Workflow] [View History]
```

**Data Source:**
- Call `antfarm workflow runs` via API
- Or proxy through nouga-api-server
- Refresh every 30 seconds

#### Section F: Priority Management
**Priority System:**
- 🔴 High: Urgent, do first
- 🟡 Medium: Normal priority
- 🟢 Low: When idle

**User Actions:**
- Click priority badge to change
- Drag tasks to reorder within priority
- System sorts: High first, then by order

### Visual Design
- Use existing dashboard card styles
- Agent cards in grid (2 columns on desktop)
- Expandable task queues
- Color-coded status and priority
- Consistent with dark theme

### Data Structure
```javascript
const agents = [
  {
    id: "claude",
    name: "Claude",
    role: "Development",
    icon: "🤖",
    status: "active", // active, idle, offline, paused
    currentTask: "Fix timeline duration",
    progress: 75,
    queue: [
      { id: 1, title: "Fix timeline", priority: "high", status: "active" },
      { id: 2, title: "Add resizing", priority: "medium", status: "pending" }
    ]
  },
  // ... other agents
];
```

### Acceptance Criteria
- [ ] Panel renamed to "Agent Management Overview"
- [ ] All 6 agents visible with status
- [ ] Current task shown for each agent
- [ ] Task queue expandable per agent
- [ ] Can add/assign tasks
- [ ] Can change priorities
- [ ] Can pause/resume agents
- [ ] Antfarm workflows integrated
- [ ] Auto-refresh or manual refresh

---

## IMPLEMENTATION ORDER

1. **Fix #1: End Date** (Projects panel)
   - Add column
   - Calculate duration
   - Update bars
   - Test

2. **Fix #2: Column Resize** (Projects panel)
   - Add resize handles
   - Save preferences
   - Test

3. **Fix #3: Agent Management** (New panel)
   - Rename panel
   - Create agent cards
   - Add task queues
   - Add controls
   - Integrate Antfarm
   - Test

---

## TESTING CHECKLIST

For each fix:
- [ ] Code implemented
- [ ] Visual check in browser
- [ ] Functionality tested
- [ ] Edge cases handled
- [ ] Report back to Alex

DO NOT DEPLOY until Alex approves each fix.
