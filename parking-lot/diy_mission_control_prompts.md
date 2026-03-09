

---

## 🛠️ ADDITIONAL DIY PROMPTS RECEIVED (Feb 23, 2026)

**Source:** "OpenClaw Mission Control: Build It Yourself" - Additional prompts

### Prompt 2: Agent Discovery API Endpoint
**Location:** `/backend/src/server.ts`
**Endpoint:** `POST /api/settings/discover-agents`
**Function:**
- Call openclawAdapter.getAgents()
- For each agent, upsert to database (Prisma)
- Return updated agents list
**Test:** `curl -X POST http://localhost:3000/api/settings/discover-agents`

### Prompt 3: Task Execution Service
**Location:** `/backend/src/services/taskExecutor.ts`
**Class:** `TaskExecutor`
**Requirements:**
- Accept task ID, command, working directory
- Create TaskRun record in DB
- Spawn child_process with command
- Capture stdout/stderr
- Broadcast output via WebSocket
- Save final status and logs to DB
**Key Methods:**
- executeTask() - Main execution flow
- broadcastTaskStream() - WebSocket broadcasting
**Features:**
- Promise-based execution
- Real-time log streaming
- Error handling
- Status persistence

---

### Prompt 4: Wire Task Execution to API
**Location:** `/backend/src/server.ts`
**Endpoint:** `POST /api/tasks/:id/run`
**Function:**
- Find task by ID
- Validate it exists
- Call taskExecutor.executeTask()
- Return stream ID
- Handle errors
**Template includes:**
- Task lookup with Prisma
- Project details retrieval
- Settings validation (allowlist)
- TaskExecutor instantiation
- Error handling

---

**Note:** These are additional prompts from the DIY Mission Control guide. More prompts likely available in full guide (Prompt 5+, frontend wiring, WebSocket client, scheduler, etc.)

**Status:** Alternative DIY approach documentation building

---
