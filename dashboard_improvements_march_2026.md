# Dashboard Improvement Requests - March 8, 2026

## 1. WORK Category Restructuring

### Move Team from People to Work
- **Current:** Team is under People
- **New:** Move to Work category
- **Rename:** "Team" → "Company Goals"
- **Content:** Keep team structure but frame as company goals

### Delete Org Chart
- Remove the current "org chart" section (not a real org chart)

### New Structure Under Work:
```
Work
├── Mission (keep existing)
├── Vision (NEW - add box)
├── Strategy (NEW - add box)
│   ├── Where do we play
│   ├── What do we offer
│   └── Go-to-market
├── Goals (keep existing)
└── Company Goals (moved from People/Team)
```

---

## 2. PROJECTS Enhancement

### Current State
- Projects listed below
- No drill-down capability

### Desired State
- **Double-click** on each project opens detailed view
- **Gantt chart** for each project showing:
  - Sub-steps/phases
  - Completion percentage
  - Target dates
  - Dependencies
- **Visual project management** with task breakdown
- **Tasks integration** — items can become tasks based on status

### My Personal Goals 2026
- Add as a **special project** under Projects
- Each sub-goal is a project phase
- Same Gantt chart/drill-down functionality
- Integrate with existing Personal Goals discussion

---

## 3. CALENDAR Enhancement

### Current State
- Calendar is empty

### Desired State
- Display all **Cron jobs** and **Heartbeat jobs** visually
- Each job shows on calendar with:
  - **What:** Description of the job
  - **Which bot/agent:** Responsible agent
  - **Communication channel:** Where notifications go
- **Click to edit** functionality for each job
- **Visual indicators** for job type (Cron vs Heartbeat)

### Cleanup Needed
- Identify and remove **duplicate jobs**
- Fix jobs from **wrong agents**
- Consolidate where possible

---

## 4. FACTORY Category

### Current Understanding
- Repository of all workflows
- May not be fully editable

### Questions to Clarify
- What workflows are currently there?
- Are they editable in-place?
- What's the difference between Factory and Pipeline?

### Potential Improvements
- Make workflows more editable
- Add discussion/comment capability
- Version control for workflow changes

---

## 5. PIPELINE Category

### Status: NEEDS EXPLANATION
- **User doesn't understand what this is for**
- Need to document purpose
- Propose improvements once purpose is clear

---

## 6. SYSTEM Category

### Streamlit Dashboard
- **Status:** Shows as OFFLINE
- **Action:** Fix the connection issue

---

## 7. RADAR Category

### Backup Status
- **Current:** 9/10
- **Target:** 10/10
- **Action:** Review backup improvements discussed previously and implement remaining items

---

## 8. MEMORY vs DOCS Clarification Needed

### Questions:
- What's the difference between Memory and Docs categories?
- How should content be organized between them?
- What's the intended use case for each?

---

## Priority Summary

| Priority | Item | Blocker |
|----------|------|---------|
| 1 | Fix API/WebSocket (Claude working on it) | In Progress |
| 2 | Fix Streamlit Dashboard (System) | Waiting on API fix |
| 3 | Work category restructure | None |
| 4 | Projects Gantt enhancement | None |
| 5 | Calendar Cron/Heartbeat visualization | None |
| 6 | Factory improvements | Need to review current state |
| 7 | Pipeline explanation | Needs documentation |
| 8 | Backup 10/10 | Review previous discussion |
| 9 | Memory vs Docs clarification | Needs explanation |

---

## Next Steps
1. Wait for Claude to complete API/WebSocket fix
2. Once dashboard is accessible, review current implementation
3. Implement changes in priority order
