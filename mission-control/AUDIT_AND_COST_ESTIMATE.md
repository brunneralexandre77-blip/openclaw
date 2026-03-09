# MISSION CONTROL - COMPLETE AUDIT & COST ESTIMATE
## Date: Feb 20, 2026
## Existing System State Analysis

---

## 1. AUDIT REPORT

### Current System State

| Component | Status | Details |
|-----------|--------|---------|
| **Backend Server** | Partially Built | Express + TypeScript structure exists, routes incomplete |
| **Database Schema** | Designed | Full Drizzle schema created, no migrations run |
| **Database File** | Not Created | `~/.openclaw/mission-control.db` does not exist |
| **Frontend React App** | Not Started | No frontend directory exists |
| **Node Modules** | Not Installed | No dependencies installed |
| **Running Service** | None | Port 3001 is empty |
| **OpenClaw Integration** | Stub Only | Real execution not implemented |
| **WebSocket** | Skeleton | Socket.io setup exists, no event handlers |

### What Exists (Backend)

| File | State | Completeness |
|------|-------|--------------|
| `backend/src/db/schema.ts` | Complete | 100% - All tables defined |
| `backend/src/db/index.ts` | Complete | 100% - DB connection ready |
| `backend/src/index.ts` | Partial | 70% - Server setup, routes mounted |
| `backend/src/routes/projects.ts` | Partial | 80% - CRUD endpoints exist |
| `backend/src/routes/tasks.ts` | Partial | 80% - CRUD + run endpoint exist |
| `backend/src/routes/agents.ts` | Partial | 80% - Sync + CRUD exist |
| `backend/src/routes/scheduler.ts` | Partial | 80% - CRUD endpoints exist |
| `backend/src/services/openclawRunner.ts` | Partial | 60% - Stub mode works, real mode needs testing |
| `backend/src/services/scheduler.ts` | Partial | 70% - node-cron integrated |
| `backend/src/services/fileIndex.ts` | Partial | 60% - Basic indexing works |

### What's Missing (Backend)

| Component | Status |
|-----------|--------|
| `backend/src/routes/chat.ts` | Not created |
| `backend/src/routes/files.ts` | Not created |
| `backend/src/routes/settings.ts` | Not created |
| Database migrations | Not run |
| Route integration testing | Not done |
| OpenClaw real mode testing | Not done |
| Path validation middleware | Not implemented |
| Error handling middleware | Not implemented |

### What's Missing (Frontend) - EVERYTHING

| Component | Status |
|-----------|--------|
| React app structure | Not created |
| Vite configuration | Not created |
| Tailwind setup | Not created |
| Routing (React Router) | Not created |
| API client (Axios/fetch) | Not created |
| WebSocket client | Not created |
| Global state (Zustand/Context) | Not created |
| UI components (shadcn/ui or custom) | Not created |
| Projects pages | Not created |
| Tasks kanban board | Not created |
| Scheduler UI | Not created |
| Chat interface | Not created |
| File browser | Not created |
| Settings page | Not created |
| Dashboard home | Not created |
| Command palette | Not created |

---

## 2. WIRING MAP

### Full Feature Wiring Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                           FRONTEND (React)                          │
├─────────────────────────────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │   Project    │  │    Task      │  │   Kanban     │              │
│  │    List      │  │   Detail     │  │    Board     │              │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘              │
│         │                  │                  │                      │
│  ┌──────▼───────┐  ┌──────▼───────┐  ┌──────▼───────┐              │
│  │  Create/Edit │  │  Run Button  │  │  Drag & Drop │              │
│  │    Form      │  │              │  │   Status     │              │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘              │
│         │                  │                  │                      │
└─────────┼──────────────────┼──────────────────┼──────────────────────┘
          │                  │                  │
          ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────────────┐
│                         API LAYER (Express)                         │
├─────────────────────────────────────────────────────────────────────┤
│  POST /api/projects         GET /api/tasks/:id/runs                 │
│  GET /api/projects/:id      POST /api/tasks/:id/run ─────┐          │
│  PUT /api/projects/:id                                   │          │
│  DELETE /api/projects/:id                                │          │
│                                                          │          │
│  POST /api/tasks          GET /api/agents               │          │
│  GET /api/tasks/:id       POST /api/agents/sync         │          │
│  PUT /api/tasks/:id       POST /api/projects/:id/agents │          │
│  DELETE /api/tasks/:id                                  │          │
│                                                          ▼          │
│  GET /api/scheduler/jobs    ┌─────────────────────────────┐         │
│  POST /api/scheduler/jobs   │  OpenClawRunner Service     │         │
│  PUT /api/scheduler/jobs/:id│  - Validate paths           │         │
│  DELETE /api/scheduler/...  │  - Pre-run scan             │         │
│  POST /api/scheduler/.../run│  - Spawn process            │         │
│                             │  - Stream logs (WebSocket)  │         │
│  GET /api/projects/:id/files│  - Post-run scan            │         │
│  POST /api/files/open-folder│  - Update DB                │         │
│                             └─────────────────────────────┘         │
│  GET /api/chat/:sessionId    ┌─────────────────────────────┐        │
│  POST /api/chat/:sessionId   │   SchedulerService          │        │
│                              │   - node-cron scheduling    │        │
│  GET /api/settings           │   - Execute jobs            │        │
│  PUT /api/settings           │   - Prevent overlap         │        │
│                              │   - Log to DB               │        │
└──────────────────────────────┴─────────────────────────────┘        │
                               │                                      │
                               ▼                                      │
┌─────────────────────────────────────────────────────────────────────┐
│                      DATABASE (SQLite)                              │
├─────────────────────────────────────────────────────────────────────┤
│  projects        agents           scheduler_jobs     chat_sessions  │
│  tasks           project_agents   scheduler_logs     chat_messages  │
│  task_runs       file_index       settings                          │
│  task_deliverables                                                  │
│  task_links                                                         │
└─────────────────────────────────────────────────────────────────────┘
```

### Wiring Status by Feature

| Feature | UI → API | API → DB | API → OpenClaw | WebSocket | Status |
|---------|----------|----------|----------------|-----------|--------|
| Projects CRUD | Not built | Working | N/A | N/A | 40% |
| Tasks CRUD | Not built | Working | N/A | N/A | 40% |
| Task Run | Not built | Working | Stub only | Skeleton | 30% |
| Agent Sync | Not built | Working | File read | N/A | 40% |
| Scheduler | Not built | Working | Integrated | Not built | 35% |
| Chat | Not built | Not built | Not built | Skeleton | 10% |
| File Browser | Not built | Not built | OS exec | N/A | 10% |

---

## 3. UPDATED ARCHITECTURE

### Recommended Architecture (Keep Existing, Add Frontend)

```
┌────────────────────────────────────────────────────────────────────┐
│                      FRONTEND (React + Vite)                       │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌──────────────┐ │
│  │   React     │ │  Tailwind   │ │   Zustand   │ │  Socket.io   │ │
│  │   Router    │ │    CSS      │ │    State    │ │   Client     │ │
│  └─────────────┘ └─────────────┘ └─────────────┘ └──────────────┘ │
└────────────────────────────────┬───────────────────────────────────┘
                                 │ HTTP + WebSocket
                                 ▼
┌────────────────────────────────────────────────────────────────────┐
│                     BACKEND (Node + Express)                       │
│  ┌─────────────┐ ┌─────────────┐ ┌─────────────┐ ┌──────────────┐ │
│  │   Express   │ │   Drizzle   │ │  Socket.io  │ │   Services   │ │
│  │   Routes    │ │    ORM      │ │   Server    │ │  (Scheduler,│ │
│  │             │ │             │ │             │ │   Runner)    │ │
│  └─────────────┘ └─────────────┘ └─────────────┘ └──────────────┘ │
└────────────────────────────────┬───────────────────────────────────┘
                                 │
            ┌────────────────────┼────────────────────┐
            ▼                    ▼                    ▼
┌───────────────┐      ┌───────────────┐     ┌──────────────┐
│    SQLite     │      │   OpenClaw    │     │ Filesystem   │
│  (mission-    │      │    CLI        │     │  (Outputs)   │
│  control.db)  │      │               │     │              │
└───────────────┘      └───────────────┘     └──────────────┘
```

### Technology Stack

| Layer | Technology | Rationale |
|-------|------------|-----------|
| Frontend | React 18 + TypeScript | Industry standard, type safety |
| Build Tool | Vite | Fast dev server, optimized builds |
| Styling | Tailwind CSS | Rapid UI development, consistent design |
| State | Zustand | Lightweight, no boilerplate |
| Backend | Express + TypeScript | Existing foundation, proven |
| ORM | Drizzle | Type-safe, SQLite optimized |
| Real-time | Socket.io | Existing in backend, robust |
| Scheduling | node-cron | Already integrated |

---

## 4. FINAL DATABASE SCHEMA

```sql
-- Projects table
CREATE TABLE projects (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  name TEXT NOT NULL,
  description TEXT,
  root_path TEXT NOT NULL,
  output_path TEXT NOT NULL,
  git_url TEXT,
  operations_cadence TEXT,
  created_at INTEGER DEFAULT (unixepoch()),
  updated_at INTEGER DEFAULT (unixepoch())
);

-- Tasks table
CREATE TABLE tasks (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  title TEXT NOT NULL,
  description TEXT,
  type TEXT CHECK(type IN ('plan', 'build', 'ops')) NOT NULL,
  priority TEXT CHECK(priority IN ('low', 'medium', 'high', 'urgent')) DEFAULT 'medium',
  status TEXT CHECK(status IN ('backlog', 'planned', 'in-progress', 'blocked', 'done')) DEFAULT 'backlog',
  due_date INTEGER,
  assignee_agent_id TEXT,
  output_folder TEXT,
  created_at INTEGER DEFAULT (unixepoch()),
  updated_at INTEGER DEFAULT (unixepoch())
);

-- Task deliverables checklist
CREATE TABLE task_deliverables (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  task_id TEXT NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
  description TEXT NOT NULL,
  completed INTEGER DEFAULT 0
);

-- Task external links
CREATE TABLE task_links (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  task_id TEXT NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
  title TEXT,
  url TEXT NOT NULL
);

-- Task execution runs
CREATE TABLE task_runs (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  task_id TEXT NOT NULL REFERENCES tasks(id) ON DELETE CASCADE,
  started_at INTEGER,
  ended_at INTEGER,
  exit_code INTEGER,
  status TEXT CHECK(status IN ('running', 'completed', 'failed', 'cancelled')) DEFAULT 'running',
  log_file_path TEXT,
  baseline_files TEXT,      -- JSON array
  produced_files TEXT,      -- JSON array
  created_at INTEGER DEFAULT (unixepoch())
);

-- Agents (synced from openclaw.json)
CREATE TABLE agents (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  name TEXT NOT NULL,
  openclaw_agent_id TEXT UNIQUE,
  notes TEXT,
  capabilities TEXT,        -- JSON array
  status TEXT DEFAULT 'available',
  created_at INTEGER DEFAULT (unixepoch())
);

-- Project-Agent assignments
CREATE TABLE project_agents (
  project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  agent_id TEXT NOT NULL REFERENCES agents(id) ON DELETE CASCADE,
  is_primary INTEGER DEFAULT 0,
  role_description TEXT,
  PRIMARY KEY (project_id, agent_id)
);

-- Scheduler jobs
CREATE TABLE scheduler_jobs (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  name TEXT NOT NULL,
  project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  job_type TEXT CHECK(job_type IN ('run_task', 'agent_prompt', 'maintenance_script')) NOT NULL,
  task_id TEXT REFERENCES tasks(id),
  agent_id TEXT REFERENCES agents(id),
  prompt TEXT,
  script_path TEXT,
  cron_expression TEXT NOT NULL,
  timezone TEXT DEFAULT 'UTC',
  enabled INTEGER DEFAULT 1,
  allow_overlap INTEGER DEFAULT 0,
  timeout_seconds INTEGER DEFAULT 1800,
  max_retries INTEGER DEFAULT 3,
  created_at INTEGER DEFAULT (unixepoch()),
  updated_at INTEGER DEFAULT (unixepoch())
);

-- Scheduler execution logs
CREATE TABLE scheduler_logs (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  job_id TEXT NOT NULL REFERENCES scheduler_jobs(id) ON DELETE CASCADE,
  started_at INTEGER,
  ended_at INTEGER,
  status TEXT CHECK(status IN ('running', 'completed', 'failed', 'cancelled', 'skipped')),
  exit_code INTEGER,
  output TEXT,
  error_message TEXT,
  retry_count INTEGER DEFAULT 0
);

-- Chat sessions per project
CREATE TABLE chat_sessions (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  agent_id TEXT REFERENCES agents(id),
  task_id TEXT REFERENCES tasks(id),
  title TEXT,
  created_at INTEGER DEFAULT (unixepoch()),
  updated_at INTEGER DEFAULT (unixepoch())
);

-- Chat messages
CREATE TABLE chat_messages (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  session_id TEXT NOT NULL REFERENCES chat_sessions(id) ON DELETE CASCADE,
  role TEXT CHECK(role IN ('user', 'assistant', 'system')) NOT NULL,
  content TEXT NOT NULL,
  attached_files TEXT,      -- JSON array
  created_at INTEGER DEFAULT (unixepoch())
);

-- File index for output directories
CREATE TABLE file_index (
  id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
  project_id TEXT NOT NULL REFERENCES projects(id) ON DELETE CASCADE,
  file_path TEXT NOT NULL,
  file_name TEXT,
  file_type TEXT,
  file_size INTEGER,
  modified_at INTEGER,
  indexed_at INTEGER DEFAULT (unixepoch()),
  UNIQUE(project_id, file_path)
);

-- Settings
CREATE TABLE settings (
  key TEXT PRIMARY KEY,
  value TEXT,
  updated_at INTEGER DEFAULT (unixepoch())
);
```

---

## 5. MILESTONE PLAN (6 MILESTONES)

### Milestone 1: Backend Foundation (Days 1-2)
**Goal**: Working backend with database

**Tasks**:
- [ ] Install dependencies (pnpm install)
- [ ] Create missing route files (chat, files, settings)
- [ ] Complete route implementations
- [ ] Run database migrations
- [ ] Test all API endpoints with curl
- [ ] Fix any TypeScript errors

**Deliverable**: Backend server runs, API responds

---

### Milestone 2: Frontend Foundation (Days 3-4)
**Goal**: React app structure ready

**Tasks**:
- [ ] Initialize React + Vite + Tailwind
- [ ] Setup routing (React Router)
- [ ] Setup state management (Zustand)
- [ ] Create API client
- [ ] Setup WebSocket client
- [ ] Create basic layout (sidebar, header)

**Deliverable**: Frontend loads, shows navigation

---

### Milestone 3: Projects & Tasks (Days 5-7)
**Goal**: Full CRUD for projects and tasks

**Tasks**:
- [ ] Projects list page
- [ ] Project create/edit forms
- [ ] Project detail view
- [ ] Tasks kanban board
- [ ] Task create/edit forms
- [ ] Drag-and-drop status changes
- [ ] Task detail modal

**Deliverable**: Can create project < 60s, move tasks on kanban

---

### Milestone 4: Task Execution (Days 8-10)
**Goal**: Run tasks with real execution

**Tasks**:
- [ ] Wire up OpenClawRunner (test stub mode)
- [ ] "Run Task" button with confirmation
- [ ] Task execution modal with log viewer
- [ ] WebSocket streaming for logs
- [ ] Run history view
- [ ] Cancel run functionality

**Deliverable**: Click "Run Task", see streaming logs

---

### Milestone 5: Agents & Scheduler (Days 11-13)
**Goal**: Working agents and cron jobs

**Tasks**:
- [ ] Agent sync from openclaw.json
- [ ] Agent assignment to projects
- [ ] Scheduler jobs list
- [ ] Create/edit job wizard
- [ ] Enable/disable toggle
- [ ] "Run now" button
- [ ] Execution logs view

**Deliverable**: Scheduled job executes at next run time

---

### Milestone 6: Chat & Files (Days 14-16)
**Goal**: Working chat and file browser

**Tasks**:
- [ ] Chat interface per project
- [ ] Agent selection
- [ ] Message streaming
- [ ] Save to task notes
- [ ] File browser tree view
- [ ] Open folder in OS
- [ ] Attach files to tasks

**Deliverable**: Chat works, can open output folders

---

### Milestone 7: Polish & UI Modernization (Days 17-18)
**Goal**: Futuristic UI, all features integrated

**Tasks**:
- [ ] Dark mode theme
- [ ] Dashboard home widgets
- [ ] Command palette (Ctrl+K)
- [ ] Real-time indicators
- [ ] Animated transitions
- [ ] Error handling UI
- [ ] Loading states

**Deliverable**: "AI Operations Command Center" aesthetic

---

## 6. IMPLEMENTATION TASKS (Detailed)

### Backend Tasks

#### B1: Complete Routes (4 hours)
- Create `backend/src/routes/chat.ts`
- Create `backend/src/routes/files.ts`
- Create `backend/src/routes/settings.ts`
- Add missing endpoints to existing routes

#### B2: Services Completion (4 hours)
- Complete OpenClawRunner real mode
- Test SchedulerService
- Add path validation middleware
- Add error handling middleware

#### B3: Database (2 hours)
- Run drizzle-kit generate
- Run migrations
- Create seed data script
- Test all queries

#### B4: Integration (4 hours)
- Test OpenClaw config reading
- Test agent sync
- Test file indexing
- WebSocket event testing

### Frontend Tasks

#### F1: Setup (4 hours)
- Initialize Vite React project
- Configure Tailwind with dark theme
- Setup React Router
- Configure Zustand store
- Create API client module
- Setup Socket.io client

#### F2: Layout (4 hours)
- Create main layout component
- Sidebar navigation
- Header with breadcrumbs
- Dark mode toggle
- Responsive design

#### F3: Projects UI (6 hours)
- Projects list page with cards
- Project create wizard
- Project detail tabs
- Project settings form

#### F4: Tasks UI (8 hours)
- Kanban board with dnd-kit
- Task card component
- Task create/edit modal
- Task detail view
- Drag-and-drop status

#### F5: Execution UI (6 hours)
- Run task button with confirmation
- Execution modal
- Log viewer with streaming
- Run history list

#### F6: Scheduler UI (6 hours)
- Jobs list table
- Create job wizard
- Cron expression builder
- Enable/disable toggle
- Execution logs viewer

#### F7: Chat UI (6 hours)
- Chat interface
- Agent selector
- Message bubbles
- Input with attachments
- Export to task feature

#### F8: Files UI (6 hours)
- File tree browser
- File preview modal
- Open folder button
- Search functionality

#### F9: Dashboard & Polish (8 hours)
- Home dashboard widgets
- Command palette
- Settings page
- Error boundaries
- Loading skeletons
- Animations

### Integration Tasks

#### I1: End-to-End Testing (8 hours)
- Test project creation flow
- Test task execution flow
- Test scheduler flow
- Test chat flow
- Test file browser

#### I2: Bug Fixes (4 hours)
- Fix any discovered issues
- Performance optimization
- Security hardening

---

## 7. SMOKE TEST CHECKLIST

### Pre-Flight Checks
- [ ] Backend starts without errors
- [ ] Frontend compiles without errors
- [ ] Database migrations applied
- [ ] WebSocket connection established

### Feature Tests

#### Projects
- [ ] Create project in < 60 seconds
- [ ] Edit project details
- [ ] Delete project
- [ ] View project detail

#### Tasks
- [ ] Create task
- [ ] Edit task
- [ ] Move task across kanban columns
- [ ] View task detail

#### Task Execution
- [ ] Click "Run Task" button
- [ ] See streaming logs in real-time
- [ ] Task completes and updates status
- [ ] View run history

#### Agents
- [ ] Sync agents from openclaw.json
- [ ] View agents list
- [ ] Assign agent to project

#### Scheduler
- [ ] Create scheduled job
- [ ] Job executes at scheduled time
- [ ] View execution logs
- [ ] Enable/disable job
- [ ] Run job manually

#### Chat
- [ ] Start chat in project
- [ ] Send message to agent
- [ ] Receive response
- [ ] Save chat to task notes

#### Files
- [ ] Browse output directory
- [ ] Open folder in OS file explorer
- [ ] Attach file to task
- [ ] Search files

#### Dashboard
- [ ] View global dashboard
- [ ] Use command palette (Ctrl+K)
- [ ] See real-time updates

### Persistence Tests
- [ ] Data persists after backend restart
- [ ] Data persists after frontend refresh
- [ ] Scheduled jobs resume after restart

---

## 8. UI MODERNIZATION SPEC

### Design System: "AI Operations Command Center"

#### Color Palette
```
--bg-primary: #0a0a0f;           // Deep space black
--bg-secondary: #12121a;         // Panel backgrounds
--bg-tertiary: #1a1a25;          // Elevated surfaces
--accent-primary: #00d4ff;       // Cyan glow
--accent-secondary: #7c3aed;     // Purple accent
--accent-success: #10b981;       // Green for success
--accent-warning: #f59e0b;       // Amber for warnings
--accent-error: #ef4444;         // Red for errors
--text-primary: #ffffff;         // White text
--text-secondary: #9ca3af;       // Muted text
--border-subtle: rgba(255,255,255,0.1);
--glow-cyan: 0 0 20px rgba(0,212,255,0.3);
```

#### Typography
- Primary: Inter (clean, modern)
- Mono: JetBrains Mono (for logs, code)
- Sizes: xs(12), sm(14), base(16), lg(18), xl(24), 2xl(32)

#### Components

##### Cards
- Background: bg-secondary
- Border: 1px solid border-subtle
- Border radius: 12px
- Shadow: subtle inner glow
- Hover: border accent-primary

##### Buttons
- Primary: bg-accent-primary, text-black
- Secondary: bg-transparent, border accent-primary
- Ghost: bg-transparent, hover:bg-white/5
- Border radius: 8px

##### Inputs
- Background: bg-tertiary
- Border: 1px solid border-subtle
- Focus: border accent-primary, glow
- Border radius: 8px

##### Status Badges
- Running: pulsing cyan dot
- Success: green check
- Error: red X
- Warning: amber triangle

#### Animations
- Page transitions: 200ms ease
- Modal open: scale + fade 150ms
- Status changes: flash + slide
- Hover: 150ms color/shadow transitions
- Loading: skeleton shimmer

#### Layout
- Sidebar: 260px fixed
- Header: 64px fixed
- Content: scrollable area
- Grid: 24px gaps
- Padding: 24px base

#### Special Effects
- Subtle grid background pattern
- Cyan glow on active elements
- Scan line effect on terminal/logs
- Smooth scroll behavior

### Key UI Components

1. **Command Palette** (Ctrl+K)
   - Modal overlay
   - Search input at top
   - Categorized results
   - Keyboard navigation

2. **Kanban Board**
   - Horizontal scroll columns
   - Drag handles on cards
   - Drop zone highlighting
   - Column headers with counts

3. **Log Viewer**
   - Monospace font
   - Auto-scroll to bottom
   - Color-coded lines
   - Search/filter
   - Copy to clipboard

4. **Chat Interface**
   - Message bubbles
   - Avatar per agent
   - Typing indicator
   - File attachment previews

5. **File Browser**
   - Tree view with expand/collapse
   - File icons by type
   - Right-click context menu
   - Breadcrumb navigation

---

## COST & TOKEN ESTIMATE

### Development Time Estimate

| Phase | Hours | Complexity |
|-------|-------|------------|
| Backend completion | 16 | Medium |
| Frontend foundation | 12 | Medium |
| Projects & Tasks UI | 20 | High |
| Task execution | 12 | High |
| Agents & Scheduler | 14 | Medium |
| Chat & Files | 16 | High |
| UI polish | 14 | Medium |
| Testing & bug fixes | 10 | Medium |
| **TOTAL** | **114 hours** | |

### Token Usage Estimate

| Deliverable | Estimated Tokens | Cost (approx) |
|-------------|------------------|---------------|
| Audit report | 8,000 | $0.16 |
| Wiring map | 6,000 | $0.12 |
| Architecture docs | 4,000 | $0.08 |
| Database schema | 3,000 | $0.06 |
| Milestone plan | 5,000 | $0.10 |
| Implementation tasks | 7,000 | $0.14 |
| Smoke test checklist | 2,000 | $0.04 |
| UI modernization spec | 6,000 | $0.12 |
| **Documentation Total** | **41,000** | **~$0.82** |
| | | |
| Backend code generation | 35,000 | $0.70 |
| Frontend code generation | 60,000 | $1.20 |
| Integration & fixes | 25,000 | $0.50 |
| **Code Generation Total** | **120,000** | **~$2.40** |
| | | |
| **GRAND TOTAL** | **~161,000 tokens** | **~$3.22** |

### Notes
- Estimate assumes efficient prompting
- Actual tokens may vary +/- 20%
- Cost based on $0.02 per 1K input tokens
- Does not include iteration/revision costs
- Does not include testing/debugging time

### Risk Factors
- **High**: OpenClaw CLI integration (unknown behavior)
- **Medium**: WebSocket reliability
- **Medium**: File system path validation edge cases
- **Low**: UI component complexity

---

## RECOMMENDATION

**Proceed with implementation?**

This is a substantial project (114 hours, ~160K tokens). The backend foundation is solid, but the frontend needs to be built entirely.

**Alternative approaches**:
1. **MVP Scope Reduction**: Build only Projects, Tasks, and Task Execution (Milestones 1-4) - ~70 hours
2. **Use Existing Template**: Adapt LLM-Council frontend as starting point - saves ~10 hours
3. **Phased Delivery**: Deliver Milestones 1-3 first, then iterate

**My recommendation**: Proceed with Milestones 1-4 (core functionality), then evaluate for 5-7.

