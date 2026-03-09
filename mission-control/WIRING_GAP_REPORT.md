# Mission Control - Wiring Gap Report
## Date: Feb 20, 2026
## Status: MVP Backend Structure Created, Frontend Not Started

---

## 1. UI ACTION → BACKEND LOGIC MAPPING

### Projects
| UI Action | Current State | Backend Route | Status |
|-----------|---------------|---------------|--------|
| View projects list | Not built | GET /api/projects | Route exists, needs testing |
| Create project | Not built | POST /api/projects | Route exists, needs validation |
| Edit project | Not built | PUT /api/projects/:id | Route exists |
| Delete project | Not built | DELETE /api/projects/:id | Route exists |
| View project detail | Not built | GET /api/projects/:id | Route exists |

### Tasks
| UI Action | Current State | Backend Route | Status |
|-----------|---------------|---------------|--------|
| View tasks | Not built | GET /api/tasks | Route exists |
| Create task | Not built | POST /api/tasks | Route exists, needs deliverables logic |
| Edit task | Not built | PUT /api/tasks/:id | Route exists |
| Delete task | Not built | DELETE /api/tasks/:id | Route exists |
| Drag-and-drop status | Not built | PUT /api/tasks/:id | Needs status-only update endpoint |
| View task detail | Not built | GET /api/tasks/:id | Route exists |

### Task Execution
| UI Action | Current State | Backend Route | Status |
|-----------|---------------|---------------|--------|
| Click "Run Task" | Not built | POST /api/tasks/:id/run | Route exists, needs OpenClaw integration |
| Stream logs | Not built | WebSocket + GET /api/runs/:id/logs | WebSocket exists, needs real implementation |
| Cancel run | Not built | DELETE /api/runs/:id | Route MISSING |
| View run history | Not built | GET /api/tasks/:id/runs | Route exists |

### Agents
| UI Action | Current State | Backend Route | Status |
|-----------|---------------|---------------|--------|
| View agents | Not built | GET /api/agents | Route MISSING |
| Sync from openclaw.json | Not built | POST /api/agents/sync | Route MISSING |
| Assign to project | Not built | POST /api/projects/:id/agents | Route MISSING |
| Remove from project | Not built | DELETE /api/projects/:id/agents/:id | Route MISSING |

### Scheduler
| UI Action | Current State | Backend Route | Status |
|-----------|---------------|---------------|--------|
| View jobs | Not built | GET /api/scheduler/jobs | Route MISSING |
| Create job | Not built | POST /api/scheduler/jobs | Route MISSING |
| Edit job | Not built | PUT /api/scheduler/jobs/:id | Route MISSING |
| Delete job | Not built | DELETE /api/scheduler/jobs/:id | Route MISSING |
| Enable/disable | Not built | POST /api/scheduler/jobs/:id/toggle | Route MISSING |
| Run now | Not built | POST /api/scheduler/jobs/:id/run | Route MISSING |
| View logs | Not built | GET /api/scheduler/jobs/:id/logs | Route MISSING |

### Chat
| UI Action | Current State | Backend Route | Status |
|-----------|---------------|---------------|--------|
| Start chat | Not built | POST /api/projects/:id/chat | Route MISSING |
| Send message | Not built | WebSocket | WebSocket stub exists, needs real implementation |
| View history | Not built | GET /api/chat/:sessionId/messages | Route MISSING |
| Save to task | Not built | POST /api/chat/:sessionId/save-to-task | Route MISSING |
| Create task from chat | Not built | POST /api/chat/:sessionId/create-task | Route MISSING |
| Export to markdown | Not built | POST /api/chat/:sessionId/export | Route MISSING |

### Files
| UI Action | Current State | Backend Route | Status |
|-----------|---------------|---------------|--------|
| Browse files | Not built | GET /api/projects/:id/files | Route MISSING |
| Search files | Not built | GET /api/projects/:id/files/search | Route MISSING |
| Open folder | Not built | POST /api/files/open-folder | Route MISSING |
| Attach to task | Not built | POST /api/files/attach-to-task | Route MISSING |
| Preview file | Not built | GET /api/files/preview | Route MISSING |

### Settings
| UI Action | Current State | Backend Route | Status |
|-----------|---------------|---------------|--------|
| View settings | Not built | GET /api/settings | Route MISSING |
| Update settings | Not built | PUT /api/settings | Route MISSING |
| View openclaw config | Not built | GET /api/settings/openclaw-config | Route MISSING |

---

## 2. BACKEND ENDPOINT → DB WRITE MAPPING

### Implemented
| Endpoint | DB Operation | Status |
|----------|--------------|--------|
| GET /api/projects | SELECT | Working |
| POST /api/projects | INSERT | Working |
| PUT /api/projects/:id | UPDATE | Working |
| DELETE /api/projects/:id | DELETE | Working |
| GET /api/tasks | SELECT | Working |
| POST /api/tasks | INSERT | Working |
| PUT /api/tasks/:id | UPDATE | Working |
| DELETE /api/tasks/:id | DELETE | Working |
| GET /api/tasks/:id/runs | SELECT | Working |

### Missing
| Endpoint | DB Operation | Status |
|----------|--------------|--------|
| POST /api/tasks/:id/run | INSERT task_runs | Stub only |
| WebSocket streaming | UPDATE task_runs | Not implemented |
| All agent routes | CRUD on agents, project_agents | Not implemented |
| All scheduler routes | CRUD on scheduler_jobs, scheduler_logs | Not implemented |
| All chat routes | CRUD on chat_sessions, chat_messages | Not implemented |
| All file routes | CRUD on file_index | Not implemented |
| All settings routes | CRUD on settings | Not implemented |

---

## 3. OPENCLAW INTEGRATION POINTS

| Feature | Integration Point | Current State | Required |
|---------|-------------------|---------------|----------|
| Agent discovery | Read ~/.openclaw/openclaw.json | Not implemented | Parse JSON, sync to DB |
| Task execution | Spawn openclaw CLI | Stub only | Real child_process with streaming |
| Chat | Send messages to agent | Not implemented | WebSocket + OpenClaw CLI |
| Config access | Read config file | Not implemented | File watcher + auto-reload |
| Path validation | Validate project roots | Basic only | Strict path allowlisting |
| Log persistence | Write to disk | Not implemented | File system writes |

---

## 4. WEBSOCKET EVENTS STATUS

| Event | Direction | Current State | Required |
|-------|-----------|---------------|----------|
| subscribe_task_run | Client → Server | Implemented | Working |
| unsubscribe_task_run | Client → Server | Implemented | Working |
| task_log | Server → Client | Stub only | Real log streaming |
| task_status_change | Server → Client | Stub only | Real status updates |
| send_chat_message | Client → Server | Stub only | Real chat integration |
| chat_message | Server → Client | Stub only | Real agent responses |
| file_index_update | Server → Client | Not implemented | Real-time file updates |

---

## 5. SERVICES STATUS

### OpenClawRunner Service
- File: `backend/src/services/openclawRunner.ts`
- Status: SKELETON ONLY
- Missing:
  - Real child_process spawning
  - Path validation
  - Log file writing
  - Artifact diff calculation
  - WebSocket broadcasting

### SchedulerService
- File: `backend/src/services/scheduler.ts`
- Status: NOT CREATED
- Missing: Entire implementation

### FileIndexService
- File: `backend/src/services/fileIndex.ts`
- Status: NOT CREATED
- Missing: Entire implementation

---

## 6. FRONTEND STATUS

| Component | Status |
|-----------|--------|
| React app structure | Not created |
| Vite config | Not created |
| Tailwind setup | Not created |
| Routing | Not created |
| API client | Not created |
| WebSocket client | Not created |
| Project pages | Not created |
| Task board | Not created |
| Scheduler UI | Not created |
| Chat UI | Not created |
| File browser | Not created |
| Settings UI | Not created |

---

## 7. CRITICAL GAPS SUMMARY

### P0 (Must Fix)
1. Create missing route files (agents, scheduler, chat, files, settings)
2. Implement OpenClawRunner service with real execution
3. Implement SchedulerService with node-cron
4. Implement FileIndexService
5. Create entire frontend React application

### P1 (Important)
1. Complete route implementations with all CRUD operations
2. Add WebSocket event handlers for real-time updates
3. Add path validation middleware
4. Implement chat service

### P2 (Polish)
1. Add error handling
2. Add input validation
3. Add logging
4. Add tests

---

## ESTIMATED COMPLETION TIME

- Backend wiring: 6-8 hours
- Frontend creation: 12-16 hours
- Integration testing: 4-6 hours
- **Total: 22-30 hours**

