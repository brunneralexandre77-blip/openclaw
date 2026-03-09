# Mission Control - Current Task List
## Date: Feb 20, 2026

## STATUS: MVP Structure Complete, Ready for Prioritization

---

## COMPLETED (Can Test Now)

### Backend
- ✅ Express server setup with TypeScript
- ✅ SQLite database with Drizzle ORM
- ✅ All API routes created (projects, tasks, agents, scheduler, files, chat, settings)
- ✅ OpenClawRunner service (stub mode)
- ✅ Scheduler service with node-cron
- ✅ FileIndex service
- ✅ WebSocket server setup

### Frontend
- ✅ React + Vite + Tailwind setup
- ✅ Routing and navigation
- ✅ Dashboard page
- ✅ Projects list and detail pages
- ✅ Create/Edit project modal
- ✅ Tasks kanban board with drag-drop
- ✅ Task detail page with log viewer
- ✅ Agents list page
- ✅ Scheduler list page
- ✅ Settings page

---

## TASKS TO PRIORITIZE

### PRIORITY 1: CRITICAL (Must Have for MVP)

| ID | Task | Description | Est. Time | Status |
|----|------|-------------|-----------|--------|
| **P1-1** | Install & Run | Test full installation and startup | 30 min | Ready |
| **P1-2** | Bug Fixes | Fix any compilation/runtime errors | 2h | Pending |
| **P1-3** | Task Create Modal | UI to create new tasks (currently missing) | 2h | Not Built |
| **P1-4** | Task Run Integration | Wire "Run Task" button to real execution | 2h | Partial |
| **P1-5** | WebSocket Logs | Ensure real-time log streaming works | 2h | Partial |

### PRIORITY 2: IMPORTANT (Should Have)

| ID | Task | Description | Est. Time | Status |
|----|------|-------------|-----------|--------|
| **P2-1** | Agent Sync | Test syncing agents from openclaw.json | 1h | Ready to Test |
| **P2-2** | Scheduler Create | Modal to create scheduled jobs | 3h | Not Built |
| **P2-3** | File Browser UI | Complete file browser with tree view | 4h | Partial |
| **P2-4** | Chat Interface | Complete chat UI with streaming | 4h | Partial |
| **P2-5** | Path Validation | Ensure all file paths are validated | 2h | Partial |

### PRIORITY 3: NICE TO HAVE (Could Have)

| ID | Task | Description | Est. Time | Status |
|----|------|-------------|-----------|--------|
| **P3-1** | Command Palette | Ctrl+K quick navigation | 3h | Not Built |
| **P3-2** | Task Edit | Edit existing tasks | 2h | Not Built |
| **P3-3** | Dashboard Widgets | Real-time stats on home | 2h | Partial |
| **P3-4** | UI Animations | Smooth transitions, glow effects | 3h | Partial |
| **P3-5** | Export Chat | Save chat to markdown file | 2h | Backend Ready |

### PRIORITY 4: POLISH (Future)

| ID | Task | Description | Est. Time | Status |
|----|------|-------------|-----------|--------|
| **P4-1** | Real OpenClaw | Connect to real OpenClaw CLI | 4h | Stub Mode |
| **P4-2** | Agent Chat | Real agent responses | 4h | Stub Mode |
| **P4-3** | File Preview | Preview file contents | 2h | Partial |
| **P4-4** | Search | Global search across projects/tasks | 3h | Not Built |
| **P4-5** | Testing | Unit + integration tests | 6h | Not Built |

---

## RECOMMENDED START ORDER

### Phase 1: Get It Running (Today)
1. **P1-1**: Install dependencies and test startup
2. **P1-2**: Fix any immediate bugs
3. **P1-3**: Build task create modal (critical missing piece)

### Phase 2: Core Features (This Week)
4. **P1-4**: Complete task run integration
5. **P1-5**: Ensure WebSocket log streaming
6. **P2-1**: Test agent sync

### Phase 3: Complete MVP (Next Week)
7. **P2-2**: Scheduler create modal
8. **P2-3**: File browser
9. **P2-4**: Chat interface

---

## QUICK START OPTIONS

### Option A: Minimal Test (2 hours)
- P1-1, P1-2, P1-3 only
- Result: Can create projects and tasks, move on kanban

### Option B: Working MVP (6 hours)
- All P1 tasks + P2-1
- Result: Fully functional project/task management

### Option C: Complete MVP (12 hours)
- All P1 + P2 tasks
- Result: Full feature set including scheduler, files, chat

### Option D: Production Ready (20+ hours)
- All tasks including P3 and P4
- Result: Polished, tested, production-ready

---

## WHICH OPTION?

**Reply with:**
- **"A"** - Quick test (2h)
- **"B"** - Working MVP (6h) - **RECOMMENDED**
- **"C"** - Complete MVP (12h)
- **Specific task IDs** (e.g., "P1-1, P1-2, P1-3")

Or tell me custom priority.
