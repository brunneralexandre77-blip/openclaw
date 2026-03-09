# DETAILED INSTRUCTIONS FOR CLAUDE

## ISSUE 1: Fix Projects Panel "Failed to fetch" Error

### Current Problem
- Projects panel shows: "Failed to load projects: Network error fetching /projects: Failed to fetch"
- API works with curl: `curl https://api.nouga.ai/api/projects` returns data
- CORS headers ARE correct (verified: Access-Control-Allow-Origin: https://nouga.ai)
- Error happens in browser only

### Root Cause Investigation
1. **Check cookie/session transmission:**
   - Verify session cookie is being sent with fetch
   - Check if auth status affects projects endpoint
   - Test: Is user authenticated when projects fetch runs?

2. **Check _taskViewProject state interference:**
   - The variable _taskViewProject might be causing skip logic
   - Check lines around: `if (panelId === "projects" && _taskViewProject !== null)`
   - This might be preventing the render

3. **Check fetch timing:**
   - Is projects fetch happening before auth completes?
   - Add sequence: auth first, then projects fetch

4. **Check panelCache logic:**
   - The cache might be returning stale/empty data
   - Force fresh fetch for projects on first load

### Required Fix
- Projects panel must load 6 projects without "Failed to fetch" error
- No console errors
- Must work on fresh page load and refresh

---

## ISSUE 2: Gantt Chart / Timeline Improvements

### Current State
- Mini timeline bars exist but don't show duration properly
- No visual distinction between main tasks and subtasks
- Column sizes not optimal

### Required Improvements

#### A. Visual Duration Bars
**Problem:** Timeline bars don't clearly show task duration

**Fix:**
1. Each task row must show a horizontal bar representing duration
2. Bar start = task start date (or today if not started)
3. Bar end = target_date (must exist for bar to show)
4. If no target_date, show placeholder or prompt to add date
5. Bar width proportional to duration (pixels or percentage)

**Implementation:**
```
| Task Name | Timeline                          |
| Task A    | [===========]                     |  <- bar shows duration
|   Subtask |     [====]                        |  <- shorter bar
```

#### B. Add End Date Field
**Problem:** Only target_date exists, need clear end/due date

**Fix:**
1. Add "End Date" or "Due Date" column (or replace Target Date)
2. Make it editable inline (date picker)
3. Use this date to calculate timeline bar width
4. Show warning if task is overdue (red color)

#### C. Column Size Adjustment
**Problem:** Target Date column too wide, Timeline too narrow

**Fix:**
1. Reduce "Date" column to ~100px (just show date, compact)
2. Increase "Timeline" column to ~300px (more space for bars)
3. Make Task Name column flexible (takes remaining space)
4. Optional: Make columns resizable by user (drag to resize)

#### D. Visual Distinction: Main Task vs Subtask
**Problem:** Main tasks and subtasks look identical

**Fix - Choose ONE or combine:**

**Option 1: Color Coding**
- Main tasks: Dark blue background or left border
- Subtasks: Light gray background or no border
- Use CSS classes: `.task-row-main` and `.task-row-sub`

**Option 2: Typography**
- Main tasks: Bold font-weight (700)
- Subtasks: Italic font-style + lighter color
- Already has CSS classes, just apply styles

**Option 3: Indentation + Icon**
- Main tasks: No indent, ▼/▶ expand button
- Subtasks: Indent 20px, └─ or → prefix
- Already implemented, enhance with colors

**Recommended: Combine Option 1 + 2**
- Main: Bold + dark blue left border
- Subtask: Italic + light gray + indent

### Visual Example
```
| Task Name          | Status      | Assigned | Date  | Timeline          |
|--------------------|-------------|----------|-------|-------------------|
| ▼ Main Task        | In Progress | Claude   | Mar 9 | [████████░░░]     |  <- Bold, blue border
|   └─ Subtask 1     | Done        | Lara     | Mar 8 |   [████░░░░░]     |  <- Italic, gray, indent
|   └─ Subtask 2     | Todo        | Ernst    | Mar 10|   [░░░░░░░░░]     |  <- Italic, gray, indent (no bar, no date)
| ▶ Another Task     | Todo        | Gordon   | -     | [░░░░░░░░░░░]     |  <- Bold, collapsed
```

### Acceptance Criteria
- [ ] Timeline bars show clear duration based on end date
- [ ] End date field exists and is editable
- [ ] Columns properly sized (date compact, timeline wide)
- [ ] Main tasks visually distinct (bold + color)
- [ ] Subtasks visually distinct (italic + indent + lighter color)
- [ ] Works on all screen sizes

---

## ISSUE 3: Antfarm Workflows Dashboard Integration

### Current State
- Antfarm is installed and running (localhost:3333)
- Workflows exist: bug-fix, feature-dev, security-audit
- Dashboard doesn't show Antfarm status
- No visibility into active workflow runs

### Required Integration

#### A. New Dashboard Panel: AI → Workflows
**Location:** Add to sidebar under "AI" section

**Button:**
- Icon: 🐜 (ant)
- Label: "Workflows"
- Position: After "Factory", before any others

**Panel Content:**

1. **Active Runs Section**
   - Show current workflow runs from Antfarm
   - Columns: Workflow | Status | Progress | Started | Actions
   - Status: running, pending, done, failed
   - Progress: "3/7 steps" or percentage

2. **Quick Start Buttons**
   - [+ New Feature] → runs `feature-dev` workflow
   - [+ Fix Bug] → runs `bug-fix` workflow  
   - [+ Security Audit] → runs `security-audit` workflow
   - Click opens modal to enter task description

3. **Workflow Status Cards**
   - Card for each active run
   - Show: workflow name, current step, assigned agent
   - Progress bar or step indicator
   - Link to view details

#### B. Data Integration
**Source:** Antfarm API or CLI

**Options:**
1. **Direct API call** (if CORS allows):
   - `fetch('http://localhost:3333/api/runs')`
   - Parse JSON response

2. **Proxy through nouga-api-server.js** (recommended):
   - Add endpoint: `GET /api/antfarm/runs`
   - Server calls `antfarm workflow runs` CLI
   - Returns parsed data to dashboard

3. **Static data for now** (if API unavailable):
   - Show example/demo data
   - Buttons show "coming soon" or trigger actual CLI commands

#### C. Visual Design
**Layout:**
```
┌─────────────────────────────────────────┐
│ 🐜 Workflows                            │
│ Antfarm · AI-powered dev automation     │
├─────────────────────────────────────────┤
│ [+ New Feature] [+ Fix Bug] [+ Audit]   │
├─────────────────────────────────────────┤
│ Active Runs                             │
│ ┌─────────────────────────────────────┐ │
│ │ feature-dev    running   3/7 steps │ │
│ │ Current: implement (Claude)        │ │
│ │ [View Details] [Stop]              │ │
│ └─────────────────────────────────────┘ │
│ ┌─────────────────────────────────────┐ │
│ │ bug-fix        done      6/6 steps │ │
│ │ Completed 2 hours ago              │ │
│ │ [View Report]                      │ │
│ └─────────────────────────────────────┘ │
└─────────────────────────────────────────┘
```

**Styling:**
- Match existing dashboard design
- Use same card/component styles
- Status colors: green (done), blue (running), yellow (pending), red (failed)

#### D. Start Workflow Modal
**When clicking [+ New Feature]:**
```
┌─────────────────────────────┐
│ Start New Workflow          │
├─────────────────────────────┤
│ Type: feature-dev           │
│                             │
│ Task Description:           │
│ [____________________]      │
│                             │
│ [Cancel] [Start Workflow]   │
└─────────────────────────────┘
```

**Action:**
- Calls `antfarm workflow run feature-dev "description"`
- Or API POST to start workflow
- Shows confirmation and adds to active runs

### Acceptance Criteria
- [ ] "Workflows" button appears in AI sidebar
- [ ] Click shows workflow panel
- [ ] Active runs displayed with status
- [ ] Quick start buttons work
- [ ] Visual design matches dashboard
- [ ] Real data from Antfarm (or realistic demo)

---

## DELIVERABLES
1. Projects panel loads without errors
2. Timeline shows visual duration bars with proper styling
3. Clear visual hierarchy (main vs subtask)
4. Antfarm Workflows panel integrated in dashboard
5. Can view and start workflows from dashboard

TEST EACH FIX BEFORE MOVING TO NEXT ISSUE.
