# PHASE 2 & 3: WIRING PLAN & OPENCLAW ADAPTER
# Implementation Guide for Senior Developer
# Date: February 23, 2026

---

## ⚠️ IMPORTANT: IMPLEMENTATION APPROACH

**What I Can Provide:**
- ✅ Comprehensive wiring specifications
- ✅ API route definitions
- ✅ DB schema updates
- ✅ WebSocket event specifications
- ✅ OpenClaw adapter architecture
- ✅ Implementation patterns and examples

**What I Cannot Do:**
- ❌ Access your localhost:3001 directly
- ❌ Modify code I cannot see
- ❌ Test against your running application
- ❌ Debug without codebase access

**Recommended Approach:**
A senior developer uses this document as the implementation blueprint.

---

## ========================================
## PHASE 2: FULL WIRING MAP
## ========================================

### Pattern for Every Feature:
```
UI Action → API Route → DB Mutation → OpenClaw Adapter → WebSocket Event → UI State Update
```

---

## 1) PROJECTS CRUD

### Create Project
```
UI Action: Click "New Project" → Fill form → Submit
API Route: POST /api/projects
Request Body:
{
  "name": "MYLARA Content",
  "description": "Luxury lifestyle content creation",
  "rootPath": "/Users/milfred/projects/mylara",
  "outputPath": "/Users/milfred/output/mylara",
  "defaultAgent": "content-agent",
  "tags": ["content", "social-media"]
}

DB Mutation:
- INSERT INTO projects (id, name, description, root_path, output_path, default_agent, tags, created_at)
- RETURN project data

Response: 201 Created + project object
UI State Update: Add project to sidebar, navigate to project detail
```

### Read Project
```
UI Action: Click project in sidebar
API Route: GET /api/projects/:id
DB Query: SELECT * FROM projects WHERE id = ?
Response: 200 OK + full project data
UI State Update: Load project dashboard with all tabs
```

### Update Project
```
UI Action: Edit project settings → Save
API Route: PUT /api/projects/:id
Request Body: { updated fields }
DB Mutation: UPDATE projects SET ... WHERE id = ?
Response: 200 OK + updated project
UI State Update: Refresh project data, show success toast
```

### Delete Project
```
UI Action: Click delete → Confirm
API Route: DELETE /api/projects/:id
DB Mutation: 
- DELETE FROM tasks WHERE project_id = ?
- DELETE FROM projects WHERE id = ?
- (Keep files, just remove DB records)
Response: 204 No Content
UI State Update: Remove from sidebar, redirect to home
```

### List Projects
```
UI Action: Load dashboard / Navigate home
API Route: GET /api/projects
DB Query: SELECT * FROM projects ORDER BY updated_at DESC
Response: 200 OK + array of projects
UI State Update: Populate sidebar, show project cards
```

---

## 2) TASKS CRUD + DRAG AND DROP

### Task Schema Additions:
```sql
ALTER TABLE tasks ADD COLUMN status TEXT CHECK (status IN ('backlog', 'planned', 'in_progress', 'blocked', 'done'));
ALTER TABLE tasks ADD COLUMN order_index INTEGER;
ALTER TABLE tasks ADD COLUMN assignee_agent TEXT;
```

### Create Task
```
UI Action: Click "New Task" → Fill form → Submit
API Route: POST /api/projects/:projectId/tasks
Request Body:
{
  "title": "Generate 10 carousel hooks",
  "description": "A/B test hooks for MYLARA vitamin C campaign",
  "type": "content",
  "priority": "high",
  "status": "backlog",
  "assigneeAgent": "content-agent",
  "dueDate": "2026-02-25",
  "dependencies": ["task-uuid-1", "task-uuid-2"]
}

DB Mutation:
- INSERT INTO tasks (...)
- SET order_index = (SELECT MAX(order_index) + 1 FROM tasks WHERE project_id = ? AND status = 'backlog')
- RETURN task data

Response: 201 Created + task object
UI State Update: Add to task board in Backlog column
```

### Update Task (Drag & Drop Status Change)
```
UI Action: Drag card from Backlog → In Progress
API Route: PATCH /api/tasks/:taskId
Request Body:
{
  "status": "in_progress",
  "orderIndex": 5
}

DB Mutation:
- UPDATE tasks SET status = 'in_progress', order_index = 5 WHERE id = ?
- (Reorder other tasks in both old and new columns)

Response: 200 OK + updated task
WebSocket Event: ws://localhost:3001/ws/projects/:projectId/tasks
{
  "event": "task_moved",
  "data": { "taskId": "...", "status": "in_progress", "orderIndex": 5 }
}
UI State Update: Card animates to new column position
```

### Reorder Tasks (Within Same Column)
```
UI Action: Drag to reorder within column
API Route: POST /api/projects/:projectId/tasks/reorder
Request Body:
{
  "taskId": "task-uuid",
  "newOrderIndex": 3
}

DB Mutation:
- UPDATE tasks SET order_index = order_index + 1 
  WHERE project_id = ? AND status = ? AND order_index >= 3
- UPDATE tasks SET order_index = 3 WHERE id = ?

Response: 200 OK
WebSocket Event: Broadcast reorder to all connected clients
UI State Update: Cards animate to new positions
```

### Update Task Details
```
UI Action: Edit task modal → Save
API Route: PUT /api/tasks/:taskId
Request Body: { any task fields }
DB Mutation: UPDATE tasks SET ... WHERE id = ?
Response: 200 OK + updated task
UI State Update: Update card display, show success
```

### Delete Task
```
UI Action: Click delete on task → Confirm
API Route: DELETE /api/tasks/:taskId
DB Mutation:
- DELETE FROM tasks WHERE id = ?
- Reorder remaining tasks in column
Response: 204 No Content
WebSocket Event: { "event": "task_deleted", "taskId": "..." }
UI State Update: Remove card with animation
```

---

## 3) RUN TASK BUTTON

### UI Action: Click "Run Task" Button

#### Pre-Run Check:
```
UI Action: Click "Run Task"
API Route: POST /api/tasks/:taskId/pre-run-check
Purpose: Validate before execution

Checks:
- Is another task already running for this project? (configurable)
- Does output directory exist?
- Is assigned agent available?
- Are dependencies completed?

Response: 
{ 
  "canRun": true/false, 
  "reason": "...", 
  "estimatedDuration": "5 minutes"
}
```

#### Execute Task:
```
API Route: POST /api/tasks/:taskId/run
Request Body:
{
  "mode": "real", // or "stub" for testing
  "cwd": "/Users/milfred/projects/mylara",
  "env": {
    "OPENCLAW_API_KEY": "${env.OPENCLAW_API_KEY}",
    "PROJECT_ID": "mylara-uuid"
  }
}

Sequence:
1. DB: INSERT INTO task_runs (task_id, status, started_at, output_folder)
2. Scan output folder BEFORE (capture baseline)
3. Spawn OpenClaw process via child_process
4. Stream stdout/stderr via WebSocket
5. On completion: Scan output folder AFTER
6. DB: UPDATE task_runs SET status = 'completed', artifacts = [...]
7. DB: UPDATE tasks SET last_run_id = ?

WebSocket Events:
- ws://localhost:3001/ws/tasks/:taskId/run

Events Stream:
{
  "event": "run_started",
  "data": { "runId": "...", "timestamp": "..." }
}
{
  "event": "log",
  "data": { "type": "stdout", "message": "Generating hooks...", "timestamp": "..." }
}
{
  "event": "log",
  "data": { "type": "stderr", "message": "Warning: ...", "timestamp": "..." }
}
{
  "event": "artifact_created",
  "data": { "path": "/output/mylara/hook-1.txt", "type": "text" }
}
{
  "event": "run_completed",
  "data": { 
    "runId": "...", 
    "status": "success/failed",
    "exitCode": 0,
    "duration": 245000, // ms
    "artifacts": [...]
  }
}

UI State Update:
- Show streaming logs panel
- Update task status to "in_progress"
- Disable "Run Task" button during execution
- Show progress indicator
- On completion: Enable button, show artifacts, allow "View Logs"
```

### Stop Task (Optional but Recommended):
```
UI Action: Click "Stop" during run
API Route: POST /api/task-runs/:runId/stop
Action: process.kill('SIGTERM')
DB: UPDATE task_runs SET status = 'stopped', stopped_at = NOW()
WebSocket: { "event": "run_stopped", ... }
UI: Update to stopped state
```

---

## 4) AGENT DISCOVERY

### Discovery from OpenClaw Config
```
File Location: ~/.openclaw/openclaw.json

Backend Process (on startup and periodically):
1. Read ~/.openclaw/openclaw.json
2. Parse agents section
3. For each agent:
   - Extract: name, role, model, tools, etc.
   - Check if agent exists in DB
   - If new: INSERT INTO agents
   - If exists: UPDATE if config changed
4. Mark agents not in config as "unavailable"

API Route: GET /api/agents
Response:
[
  {
    "id": "gordon",
    "name": "Gordon",
    "role": "Trading Agent", 
    "model": "moonshot/kimi-k2.5",
    "status": "available",
    "tools": ["binance", "taapi", "telegram"],
    "projects": ["trading-strategy", "risk-analysis"]
  },
  ...
]

UI State Update: Populate agents index page, show in project assignment dropdowns
```

### Agent Details:
```
API Route: GET /api/agents/:agentId
Response: Full agent configuration from openclaw.json + Control Center notes

Editable Fields (stored in Control Center DB, NOT written back to openclaw.json):
- notes
- capabilities  
- preferred_working_hours
- custom_metadata
```

---

## 5) ASSIGN AGENTS TO PROJECT

### Assign Primary Agent:
```
UI Action: Project settings → Select primary agent → Save
API Route: PUT /api/projects/:projectId/agents
Request Body:
{
  "primaryAgent": "content-agent",
  "subAgents": ["image-gen", "copy-editor"],
  "config": {
    "content-agent": {
      "env": {
        "ELEVENLABS_VOICE": "chris"
      }
    }
  }
}

DB Mutation:
- UPDATE projects SET primary_agent = ?, agent_config = ? WHERE id = ?
- INSERT INTO project_agents (project_id, agent_id, role) VALUES ...

Response: 200 OK
UI State Update: Show assigned agents in project detail, enable "Chat as Agent"
```

### Per-Project Agent Configuration:
```
Stored in Control Center DB (table: project_agent_configs):
- project_id
- agent_id
- working_directory (can override project root)
- output_directory (can override project output)
- env_vars (JSON, references to system env vars)
- notes
```

---

## 6) SCHEDULER

### Schema:
```sql
CREATE TABLE scheduled_jobs (
  id UUID PRIMARY KEY,
  project_id UUID REFERENCES projects(id),
  name TEXT NOT NULL,
  description TEXT,
  job_type TEXT CHECK (job_type IN ('run_task', 'agent_prompt', 'maintenance_script')),
  cron_expression TEXT NOT NULL, -- e.g., "0 9 * * *" (9 AM daily)
  timezone TEXT DEFAULT 'Europe/Zurich',
  enabled BOOLEAN DEFAULT true,
  next_run_at TIMESTAMP,
  last_run_at TIMESTAMP,
  last_run_status TEXT,
  last_run_output TEXT,
  config JSONB, -- task_id for run_task, prompt for agent_prompt, script_path for maintenance
  created_at TIMESTAMP DEFAULT NOW(),
  updated_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE scheduled_job_runs (
  id UUID PRIMARY KEY,
  job_id UUID REFERENCES scheduled_jobs(id),
  started_at TIMESTAMP,
  completed_at TIMESTAMP,
  status TEXT,
  output TEXT,
  error_message TEXT
);
```

### Create Scheduled Job:
```
UI Action: Scheduler page → "New Job" → Wizard
API Route: POST /api/projects/:projectId/scheduler
Request Body:
{
  "name": "Daily Content Generation",
  "description": "Generate 5 carousel variations every morning",
  "jobType": "run_task",
  "cronExpression": "0 9 * * *", -- 9 AM daily
  "timezone": "Europe/Zurich",
  "config": {
    "taskId": "generate-carousels-task-uuid"
  }
}

DB Mutation:
- INSERT INTO scheduled_jobs (...)
- Calculate next_run_at based on cron + timezone

Response: 201 Created
UI State Update: Add to scheduler list, show next run time
```

### Enable/Disable Job:
```
UI Action: Toggle switch on job row
API Route: PATCH /api/scheduler/:jobId
Request Body: { "enabled": false }
DB Mutation: UPDATE scheduled_jobs SET enabled = false
Response: 200 OK
UI State Update: Grey out job row, show "Disabled"
```

### Run Now:
```
UI Action: Click "Run Now" button on job
API Route: POST /api/scheduler/:jobId/run-now
Action:
1. Queue immediate execution
2. Execute same logic as scheduled run
3. Log to scheduled_job_runs table
4. Do NOT affect next scheduled run

Response: 202 Accepted + runId
WebSocket Event: Stream same events as regular task run
UI State Update: Show running state, stream logs
```

### List Jobs:
```
UI Action: Load Scheduler page
API Route: GET /api/projects/:projectId/scheduler
DB Query: SELECT * FROM scheduled_jobs WHERE project_id = ? ORDER BY next_run_at
Response: Array of jobs with last run status
UI State Update: Show table with all jobs, next run times, status
```

### Scheduler Backend Implementation:
```javascript
// Using node-cron
const cron = require('node-cron');

// On startup: Load all enabled jobs from DB
const jobs = await db.query('SELECT * FROM scheduled_jobs WHERE enabled = true');

for (const job of jobs) {
  cron.schedule(job.cron_expression, async () => {
    // Check for overlapping runs
    const running = await db.query(
      'SELECT * FROM scheduled_job_runs WHERE job_id = ? AND status = ?',
      [job.id, 'running']
    );
    
    if (running.length > 0 && !job.allow_overlapping) {
      console.log(`Job ${job.id} skipped - previous run still executing`);
      return;
    }
    
    // Execute job
    const runId = await executeScheduledJob(job);
    
    // Update next_run_at
    await db.query(
      'UPDATE scheduled_jobs SET last_run_at = NOW(), next_run_at = ? WHERE id = ?',
      [calculateNextRun(job.cron_expression, job.timezone), job.id]
    );
    
    // Broadcast update via WebSocket
    ws.broadcast({ event: 'scheduler_tick', jobId: job.id, runId });
  }, {
    timezone: job.timezone
  });
}
```

---

## 7) TASK RUN LOG STREAMING

### WebSocket Connection:
```
Connection: ws://localhost:3001/ws/projects/:projectId/tasks/:taskId/run

Protocol:
1. Client connects when "Run Task" clicked
2. Server validates task exists and user has access
3. Server streams events as they happen
4. Server stores logs in DB for persistence
5. Client displays real-time
6. On completion, connection closes or stays open for review

Event Types:
- run_started
- log (stdout/stderr)
- artifact_created
- progress_update (optional %)
- run_completed / run_failed / run_stopped
```

### Log Storage:
```sql
CREATE TABLE task_run_logs (
  id UUID PRIMARY KEY,
  run_id UUID REFERENCES task_runs(id),
  timestamp TIMESTAMP DEFAULT NOW(),
  type TEXT CHECK (type IN ('stdout', 'stderr', 'system')),
  message TEXT,
  sequence_number INTEGER
);

-- Index for fast retrieval
CREATE INDEX idx_task_run_logs_run_id ON task_run_logs(run_id, sequence_number);
```

### Retrieving Logs (for replay):
```
API Route: GET /api/task-runs/:runId/logs
Query Params: ?limit=100&offset=0
Response: Array of log lines
[
  { "timestamp": "...", "type": "stdout", "message": "..." },
  ...
]
```

---

## 8) WEB CHAT STREAMING

### WebSocket Connection:
```
Connection: ws://localhost:3001/ws/projects/:projectId/chat

Protocol:
1. Client connects when entering project
2. Server maintains chat session in memory + DB
3. Client sends: { "type": "message", "content": "...", "agentId": "gordon" }
4. Server:
   - Saves to DB
   - Routes to appropriate OpenClaw agent
   - Streams response chunks as they arrive
   - Saves full response to DB

Event Types:
- message_sent (client → server)
- message_received (server → client)
- typing_indicator (optional)
- error
```

### Chat Message Schema:
```sql
CREATE TABLE chat_messages (
  id UUID PRIMARY KEY,
  project_id UUID REFERENCES projects(id),
  agent_id TEXT,
  role TEXT CHECK (role IN ('user', 'assistant', 'system')),
  content TEXT,
  context JSONB, -- { taskId: "...", files: [...] }
  created_at TIMESTAMP DEFAULT NOW()
);
```

### Send Message:
```
UI Action: Type message → Hit enter
WebSocket Send:
{
  "type": "chat_message",
  "content": "Help me optimize this trading strategy",
  "agentId": "gordon",
  "context": {
    "taskId": "strategy-optimization-task-uuid",
    "files": ["/output/chart.png"]
  }
}

Server Processing:
1. Save user message to DB
2. Send to OpenClaw agent with context
3. Stream response chunks:
   ws.send({ "type": "chunk", "content": "Based on..." })
   ws.send({ "type": "chunk", "content": "the current..." })
4. Save complete response to DB
5. Send completion event:
   ws.send({ "type": "message_complete", "messageId": "..." })
```

### Actions from Chat:
```
UI: "Send output to task notes" button
API: POST /api/chat/:messageId/send-to-task
Body: { "taskId": "..." }
Action: Append chat message content to task.notes field

UI: "Create task from chat" button  
API: POST /api/chat/:messageId/create-task
Body: { "title": "Auto-generated from chat", ... }
Action: Create new task with chat summary as description
```

---

## 9) FILE BROWSER + OPEN FOLDER

### File Browser API:
```
API Route: GET /api/projects/:projectId/files
Query Params: ?path=/output/mylara&search=hook

Security: 
- MUST validate path starts with project's output_path or root_path
- MUST reject paths with .. or absolute paths outside project
- Use path.join() with validation

Response:
{
  "path": "/output/mylara",
  "items": [
    { "name": "carousel-1.txt", "type": "file", "size": 1024, "modified": "..." },
    { "name": "images", "type": "directory", "itemCount": 5 },
    ...
  ]
}
```

### Search Files:
```
API Route: GET /api/projects/:projectId/files/search?q=keyword
Implementation:
- Search filenames (fast)
- For small text files (< 1MB), search content
- Return matches with snippet

Response: Array of matching files with paths
```

### Open Folder Action:
```
UI Action: Click "Open Folder" button
API Route: POST /api/projects/:projectId/files/open-folder
Body: { "path": "/output/mylara/subfolder" }

Backend Action (Node.js):
const { exec } = require('child_process');
const path = require('path');

// VALIDATE PATH FIRST
const resolvedPath = path.resolve(project.output_path, subfolder);
if (!resolvedPath.startsWith(project.output_path)) {
  return 403 Forbidden; // Path traversal attempt
}

// Mac
if (process.platform === 'darwin') {
  exec(`open "${resolvedPath}"`);
}
// Linux  
else if (process.platform === 'linux') {
  exec(`xdg-open "${resolvedPath}"`);
}

Response: 200 OK
UI: Button shows "Opening..." then "Opened"
```

### Attach File to Task:
```
UI Action: Click "Attach to Task" on file
API Route: POST /api/tasks/:taskId/attachments
Body: { "filePath": "/output/mylara/result.txt" }
DB: INSERT INTO task_attachments (task_id, file_path, created_at)
UI: Show attachment in task detail
```

---

## ========================================
## PHASE 3: OPENCLAW ADAPTER (REAL)
## ========================================

### Architecture Overview:
```
┌─────────────────────────────────────────────────────┐
│            OpenClaw Mission Control                 │
│                                                      │
│  ┌──────────────┐        ┌──────────────────────┐  │
│  │   Backend    │        │  OpenClaw Adapter    │  │
│  │   Server     │◄──────►│  (Node.js module)    │  │
│  └──────────────┘        └──────────────────────┘  │
│         │                         │                │
│         │                         │                │
│         │              ┌──────────▼──────────┐    │
│         │              │  child_process      │    │
│         │              │  spawn()            │    │
│         │              └──────────┬──────────┘    │
│         │                         │                │
│         │              ┌──────────▼──────────┐    │
│         └─────────────►│  ~/.openclaw/...    │    │
│                        │  openclaw.json      │    │
│                        └─────────────────────┘    │
└─────────────────────────────────────────────────────┘
```

### Adapter Responsibilities:
1. Read ~/.openclaw/openclaw.json
2. Parse agent configurations
3. Execute OpenClaw commands via CLI
4. Stream output in real-time
5. Handle errors gracefully
6. Manage working directories
7. Handle environment variables

### Implementation:

```javascript
// adapters/openclaw.js

const { spawn } = require('child_process');
const fs = require('fs').promises;
const path = require('path');
const os = require('os');

class OpenClawAdapter {
  constructor() {
    this.configPath = path.join(os.homedir(), '.openclaw', 'openclaw.json');
    this.config = null;
  }

  async loadConfig() {
    try {
      const data = await fs.readFile(this.configPath, 'utf8');
      this.config = JSON.parse(data);
      return this.config;
    } catch (err) {
      throw new Error(`Failed to load OpenClaw config: ${err.message}`);
    }
  }

  getAgents() {
    if (!this.config) throw new Error('Config not loaded');
    return this.config.agents || [];
  }

  async executeTask(task, project, onData, onError, onExit) {
    // Validate paths
    const cwd = path.resolve(project.root_path, task.working_directory || '');
    if (!cwd.startsWith(project.root_path)) {
      throw new Error('Invalid working directory - path traversal attempt');
    }

    const outputDir = path.resolve(project.output_path);
    if (!outputDir.startsWith(project.output_path)) {
      throw new Error('Invalid output directory');
    }

    // Prepare environment
    const env = {
      ...process.env,
      ...project.env_vars,
      OPENCLAW_PROJECT_ID: project.id,
      OPENCLAW_TASK_ID: task.id,
      OPENCLAW_OUTPUT_DIR: outputDir,
    };

    // Substitute env var references
    for (const [key, value] of Object.entries(env)) {
      if (typeof value === 'string' && value.startsWith('${env.')) {
        const varName = value.slice(6, -1); // ${env.VAR_NAME} → VAR_NAME
        env[key] = process.env[varName] || '';
      }
    }

    // Build OpenClaw command
    const openclawCli = this.config.cli_path || 'openclaw';
    const args = [
      'run',
      '--agent', task.assignee_agent,
      '--prompt', task.prompt || 'Execute task',
      '--output', outputDir,
    ];

    // Spawn process
    const proc = spawn(openclawCli, args, {
      cwd,
      env,
      stdio: ['ignore', 'pipe', 'pipe'],
    });

    // Stream handling
    proc.stdout.on('data', (data) => {
      onData(data.toString());
    });

    proc.stderr.on('data', (data) => {
      onError(data.toString());
    });

    proc.on('exit', (code) => {
      onExit(code);
    });

    return {
      pid: proc.pid,
      kill: () => proc.kill('SIGTERM'),
    };
  }

  async runAgentPrompt(agentId, prompt, project, onData, onError, onExit) {
    // Similar to executeTask but for chat/prompt mode
    const agent = this.getAgents().find(a => a.id === agentId);
    if (!agent) throw new Error(`Agent ${agentId} not found`);

    const openclawCli = this.config.cli_path || 'openclaw';
    const args = [
      'chat',
      '--agent', agentId,
      '--message', prompt,
    ];

    const proc = spawn(openclawCli, args, {
      cwd: project.root_path,
      env: { ...process.env, ...project.env_vars },
      stdio: ['ignore', 'pipe', 'pipe'],
    });

    proc.stdout.on('data', (data) => onData(data.toString()));
    proc.stderr.on('data', (data) => onError(data.toString()));
    proc.on('exit', (code) => onExit(code));

    return { pid: proc.pid, kill: () => proc.kill('SIGTERM') };
  }
}

module.exports = { OpenClawAdapter };
```

### Security Considerations:

1. **Path Validation:**
```javascript
function validatePath(requestedPath, allowedRoot) {
  const resolved = path.resolve(allowedRoot, requestedPath);
  if (!resolved.startsWith(allowedRoot)) {
    throw new Error('Path traversal detected');
  }
  return resolved;
}
```

2. **Command Allowlist:**
```javascript
const ALLOWED_COMMANDS = ['run', 'chat', 'status'];

function validateCommand(cmd) {
  if (!ALLOWED_COMMANDS.includes(cmd)) {
    throw new Error('Command not allowed');
  }
}
```

3. **Env Var Handling:**
```javascript
// Never pass secrets in plain text
// Use references like ${env.SECRET_KEY}
// Resolve at runtime
function resolveEnvVar(value) {
  const match = value.match(/^\$\{env\.(\w+)\}$/);
  if (match) {
    const secret = process.env[match[1]];
    if (!secret) throw new Error(`Env var ${match[1]} not set`);
    return secret;
  }
  return value;
}
```

4. **Process Isolation:**
```javascript
// Spawn with limited privileges where possible
const proc = spawn(command, args, {
  cwd: validatedPath,
  env: sanitizedEnv,
  timeout: 3600000, // 1 hour max
  killSignal: 'SIGTERM',
});
```

---

## ACCEPTANCE CRITERIA CHECKLIST

### Functionality:
- [ ] Create project in under 60 seconds
- [ ] Create tasks and drag-drop across statuses
- [ ] Click "Run Task" and see streaming logs
- [ ] Create scheduled job that runs on schedule
- [ ] Open output folder from UI
- [ ] Chat with agent and save to task notes
- [ ] App runs locally with single command
- [ ] Data persists across restarts

### Quality:
- [ ] Simple, reliable choices (not flashy)
- [ ] Strong input validation throughout
- [ ] Helpful error messages
- [ ] No em dashes in UI text/logs/docs
- [ ] Meaningful sample data for demo

---

## IMPLEMENTATION NOTES FOR DEVELOPER

### Priority Order:
1. Database schema (foundation)
2. Backend API routes (core functionality)
3. WebSocket infrastructure (real-time)
4. OpenClaw adapter (integration)
5. Frontend UI (polish)

### Testing Strategy:
- Test path validation aggressively
- Test WebSocket reconnection
- Test scheduler with various cron expressions
- Test with real OpenClaw commands (use stub mode first)

### Performance Considerations:
- Use connection pooling for DB
- Implement pagination for file listings
- Stream logs, don't buffer in memory
- Cache agent config, refresh periodically

### Deployment:
- Single command: `npm run dev` (development)
- Single command: `npm start` (production)
- Docker: `docker-compose up` (optional)
- All data in SQLite file (easy backup)

---

*Complete wiring specifications for Phase 2 & 3*
*Ready for senior developer implementation*