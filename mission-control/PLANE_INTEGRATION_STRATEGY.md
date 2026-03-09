# Mission Control - Plane Integration Strategy
## Corrected Approach - Feb 20, 2026

## PROBLEM WITH MY PREVIOUS APPROACH
I was building a replacement for Plane when Plane is already:
- ✅ Running on http://localhost:3000
- ✅ Has 16 projects configured
- ✅ Has 27 goals in "I Goals 2026"
- ✅ Has 30+ tasks
- ✅ Daily 8am briefings working

## CORRECT ARCHITECTURE

```
┌─────────────────────────────────────────────────────────────────┐
│                     USER WORKFLOW                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐      ┌──────────────────┐                    │
│  │   PLANE      │      │  MISSION CONTROL │                    │
│  │  (Port 3000) │      │   (Port 3001)    │                    │
│  ├──────────────┤      ├──────────────────┤                    │
│  │              │      │                  │                    │
│  │ • Projects   │◄────►│ • Execute Tasks  │                    │
│  │ • Tasks      │      │ • Stream Logs    │                    │
│  │ • Kanban     │      │ • Browse Files   │                    │
│  │ • Roadmaps   │      │ • Agent Chat     │                    │
│  │ • Goals      │      │ • Scheduler      │                    │
│  │ • Teams      │      │ • Quick Actions  │                    │
│  │              │      │                  │                    │
│  └──────────────┘      └──────────────────┘                    │
│         │                       │                               │
│         └───────────┬───────────┘                               │
│                     │                                           │
│                     ▼                                           │
│         ┌──────────────────┐                                    │
│         │   OPENCLAW CLI   │                                    │
│         │  ~/.openclaw/    │                                    │
│         └──────────────────┘                                    │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## WHAT MISSION CONTROL SHOULD DO

### 1. Read-Only Sync from Plane
- Pull projects, tasks, statuses from Plane API
- Display them in Mission Control dashboard
- **Do NOT duplicate Plane's functionality**

### 2. Add OpenClaw-Specific Features
- **Task Execution**: "Run this Plane task with OpenClaw"
- **Log Streaming**: Real-time logs from OpenClaw runs
- **File Browser**: Browse output folders linked to Plane tasks
- **Agent Chat**: Chat with agents about Plane projects
- **Scheduler**: Cron jobs that trigger Plane task execution

### 3. Quick Actions
- One-click "Run Task" from Plane
- Quick file access
- Agent assignment
- Output folder opening

## PLANE API INTEGRATION

### Plane API Endpoints Available
```
GET    /api/v1/workspaces/{slug}/projects
GET    /api/v1/workspaces/{slug}/projects/{id}
GET    /api/v1/workspaces/{slug}/issues
POST   /api/v1/workspaces/{slug}/issues
PATCH  /api/v1/workspaces/{slug}/issues/{id}
DELETE /api/v1/workspaces/{slug}/issues/{id}
```

### Sync Strategy
```javascript
// Mission Control syncs FROM Plane
// - Read projects, tasks, statuses
// - Add OpenClaw metadata (output folders, agent assignments)
// - Trigger OpenClaw execution
// - Write execution results back to Plane as comments/updates
```

## REVISED FEATURES

### Keep in Plane (Don't Rebuild)
- ❌ Project creation/management
- ❌ Task creation/editing
- ❌ Kanban board
- ❌ Roadmaps
- ❌ Team management
- ❌ Goals tracking

### Add in Mission Control
- ✅ Task execution button (triggers OpenClaw)
- ✅ Real-time log streaming
- ✅ Output file browser
- ✅ Agent chat per project
- ✅ Scheduler for recurring runs
- ✅ Quick stats dashboard
- ✅ Open folder in OS

## TECHNICAL APPROACH

### Option 1: Plane Plugin/Iframe
- Embed Mission Control in Plane as iframe
- Share authentication
- Tight integration

### Option 2: Side-by-Side Dashboard
- Mission Control as separate app (port 3001)
- Links to Plane (port 3000)
- "Open in Plane" buttons
- "Execute in Mission Control" buttons

### Option 3: API Bridge
- Mission Control reads Plane API
- Adds execution layer
- Writes results back to Plane

## RECOMMENDED: Option 2 (Side-by-Side)

Why:
- Plane stays as primary project management
- Mission Control adds OpenClaw operations
- Clear separation of concerns
- Easier to maintain
- Can link between them

## IMPLEMENTATION PLAN (Revised)

### Phase 1: Plane Integration (4 hours)
1. Connect to Plane API
2. Sync projects and tasks
3. Display in Mission Control
4. Link back to Plane

### Phase 2: Task Execution (4 hours)
1. "Execute Task" button
2. OpenClaw runner integration
3. Log streaming
4. Update Plane with results

### Phase 3: File & Chat (4 hours)
1. Output folder browser
2. Agent chat interface
3. Scheduler

### Total: 12 hours (vs 45 hours for full rebuild)

## ACCEPTANCE CRITERIA (Revised)

- [ ] Can see Plane projects in Mission Control
- [ ] Can see Plane tasks in Mission Control
- [ ] Can click "Execute" on a Plane task
- [ ] See streaming logs in Mission Control
- [ ] Can browse output files
- [ ] Can chat with agents about tasks
- [ ] Scheduler runs Plane tasks on schedule

## DECISION NEEDED

**Option A**: Integrate with existing Plane (12h, leverages existing work)
**Option B**: Keep what I built as standalone (test what exists)

Which approach do you want?
