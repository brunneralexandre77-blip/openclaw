# Mission Control Dashboard - Detailed Specification
## Complete Feature Breakdown & Implementation Guide
## Saved: Feb 20, 2026

---

## ARCHITECTURE OVERVIEW

```
┌─────────────────────────────────────────────────────────────┐
│                    MISSION CONTROL DASHBOARD               │
│                      (React + TypeScript)                  │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │
│  │   Global    │  │   Project   │  │   Agent     │        │
│  │  Dashboard  │  │   Detail    │  │   Chat      │        │
│  └─────────────┘  └─────────────┘  └─────────────┘        │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │
│  │  Scheduler  │  │  File Browser│  │   Tasks     │        │
│  │   (Cron)    │  │  (Outputs)   │  │   Board     │        │
│  └─────────────┘  └─────────────┘  └─────────────┘        │
└──────────────────────────┬──────────────────────────────────┘
                           │ WebSocket + HTTP
                           ▼
┌─────────────────────────────────────────────────────────────┐
│                    NODE.JS BACKEND                         │
│              (Express + TypeScript + SQLite)               │
├─────────────────────────────────────────────────────────────┤
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │
│  │   Task      │  │  Scheduler  │  │    Chat     │        │
│  │   API       │  │  (node-cron)│  │   API       │        │
│  └─────────────┘  └─────────────┘  └─────────────┘        │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐        │
│  │  OpenClaw   │  │   Agent     │  │    File     │        │
│  │   Runner    │  │   Manager   │  │   Browser   │        │
│  └─────────────┘  └─────────────┘  └─────────────┘        │
└─────────────────────────────────────────────────────────────┘
                           │
           ┌───────────────┼───────────────┐
           ▼               ▼               ▼
    ┌─────────────┐  ┌──────────┐  ┌──────────────┐
    │   SQLite    │  │OpenClaw  │  │  Filesystem  │
    │   (Data)    │  │  CLI     │  │  (Outputs)   │
    └─────────────┘  └──────────┘  └──────────────┘
```

---

## A. TASKS MODULE

### Task Types
1. **Plan Task**: Research, PRD (Product Requirements Doc), Roadmap
2. **Build Task**: Feature build, Bug fix, Implementation
3. **Ops Task**: Monitoring, Outreach, Reporting, Recurring maintenance

### Task Fields
| Field | Type | Description |
|-------|------|-------------|
| Title | string | Task name |
| Description | text | Detailed description |
| Type | enum | plan / build / ops |
| Priority | enum | low / medium / high / urgent |
| Status | enum | backlog / planned / in-progress / blocked / done |
| Due Date | date | Optional deadline |
| Project | relation | Linked project |
| Assignee Agent | relation | Primary agent responsible |
| Dependencies | array | Task IDs that must complete first |
| Links | array | URLs, docs (title + URL) |
| Output Folder | path | Pointer to output directory |
| Deliverables | checklist | Expected outputs (checkbox list) |

### Task Execution
```
┌─────────────────────────────────────────────┐
│            "RUN TASK" WORKFLOW             │
└─────────────────────────────────────────────┘

1. User clicks "Run Task" button
   ↓
2. Backend validates:
   - Task exists
   - Output folder path is allowlisted
   - Agent is available
   ↓
3. Pre-run scan:
   - Scan output folder
   - Store file list (baseline)
   ↓
4. Execute OpenClaw:
   - Spawn child process
   - Stream stdout/stderr to UI (WebSocket)
   - Save logs to disk: {output}/logs/{task_id}_{timestamp}.log
   ↓
5. Post-run scan:
   - Scan output folder again
   - Diff with baseline
   - Store produced artifacts list
   ↓
6. Update task:
   - Status: completed / failed
   - Start/end timestamps
   - Exit code
   - Log file path
   - Artifacts produced
```

### Database Schema (Tasks)
```sql
CREATE TABLE tasks (
  id TEXT PRIMARY KEY,
  title TEXT NOT NULL,
  description TEXT,
  type TEXT CHECK(type IN ('plan', 'build', 'ops')),
  priority TEXT CHECK(priority IN ('low', 'medium', 'high', 'urgent')),
  status TEXT CHECK(status IN ('backlog', 'planned', 'in-progress', 'blocked', 'done')),
  due_date DATETIME,
  project_id TEXT REFERENCES projects(id),
  assignee_agent_id TEXT REFERENCES agents(id),
  output_folder TEXT,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE task_dependencies (
  task_id TEXT REFERENCES tasks(id),
  depends_on_task_id TEXT REFERENCES tasks(id),
  PRIMARY KEY (task_id, depends_on_task_id)
);

CREATE TABLE task_links (
  id TEXT PRIMARY KEY,
  task_id TEXT REFERENCES tasks(id),
  title TEXT,
  url TEXT NOT NULL
);

CREATE TABLE task_deliverables (
  id TEXT PRIMARY KEY,
  task_id TEXT REFERENCES tasks(id),
  description TEXT,
  completed BOOLEAN DEFAULT FALSE
);

CREATE TABLE task_runs (
  id TEXT PRIMARY KEY,
  task_id TEXT REFERENCES tasks(id),
  started_at DATETIME,
  ended_at DATETIME,
  exit_code INTEGER,
  status TEXT CHECK(status IN ('running', 'completed', 'failed', 'cancelled')),
  log_file_path TEXT,
  baseline_files TEXT, -- JSON array of files before run
  produced_files TEXT, -- JSON array of files after run
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## B. AGENTS MODULE

### Agents Index Page
**Display**:
- All agents from `~/.openclaw/openclaw.json`
- Agent name, ID, capabilities
- Which projects use each agent
- Status indicator (available/busy/offline)
- Quick "Chat as Agent" button

### Agent Capabilities
**Editable fields** (stored in Control Center DB, NOT written back to openclaw.json):
- Notes (free text)
- Capabilities list (tags)
- Preferred use cases
- Performance rating (manual)

### Per-Project Agent Loadout
**Configuration**:
```json
{
  "project_id": "proj_123",
  "primary_agent": "agent_456",
  "sub_agents": ["agent_789", "agent_abc"],
  "default_prompt_template": "...",
  "context_window": "project_files"
}
```

### "Chat as Agent" Feature
- Opens chat interface
- Pre-selects the agent
- Project context automatically included

### Database Schema (Agents)
```sql
CREATE TABLE agents (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  openclaw_agent_id TEXT UNIQUE, -- Reference to openclaw.json
  notes TEXT,
  capabilities TEXT, -- JSON array
  status TEXT DEFAULT 'available',
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE project_agents (
  project_id TEXT REFERENCES projects(id),
  agent_id TEXT REFERENCES agents(id),
  is_primary BOOLEAN DEFAULT FALSE,
  role_description TEXT,
  PRIMARY KEY (project_id, agent_id)
);
```

---

## C. SCHEDULER MODULE (CRON JOBS)

### Scheduler Page Features
**List View**:
- Job name
- Associated project
- Schedule (cron expression + human readable)
- Enabled/disabled toggle
- Last run time
- Next run time
- Run count / success rate

### Create Job Wizard
**Steps**:
1. **Select Project**: Dropdown of existing projects
2. **Select Job Type**:
   - Run task (select existing task)
   - Run agent prompt (custom prompt)
   - Run maintenance script (shell script path)
3. **Schedule**: 
   - Visual cron builder (dropdowns: minute, hour, day, month, weekday)
   - Raw cron input field
   - Human-readable preview: "Runs every day at 8:00 AM"
   - Timezone selector (default to system)
4. **Configuration**:
   - Allow overlapping runs? (default: no)
   - Timeout (default: 30 min)
   - Retry on failure? (default: yes, max 3)
5. **Review & Save**

### Actions
- **Run Now**: Execute immediately (one-off)
- **Enable/Disable**: Toggle without deleting
- **Edit**: Modify schedule or configuration
- **Delete**: Remove job
- **View Logs**: Execution history

### Implementation (node-cron)
```javascript
// Backend scheduler service
const cron = require('node-cron');
const { spawn } = require('child_process');

class SchedulerService {
  constructor(db) {
    this.db = db;
    this.jobs = new Map(); // job_id -> cron task
    this.loadJobs();
  }

  loadJobs() {
    // Load from SQLite on startup
    const jobs = this.db.prepare('SELECT * FROM scheduler_jobs WHERE enabled = 1').all();
    jobs.forEach(job => this.scheduleJob(job));
  }

  scheduleJob(job) {
    // Prevent overlapping runs
    if (this.jobs.has(job.id) && !job.allow_overlap) {
      return; // Already running
    }

    const task = cron.schedule(job.cron_expression, async () => {
      await this.executeJob(job);
    }, {
      scheduled: true,
      timezone: job.timezone
    });

    this.jobs.set(job.id, task);
  }

  async executeJob(job) {
    const startTime = Date.now();
    
    // Check for overlapping run
    if (!job.allow_overlap && this.isJobRunning(job.id)) {
      console.log(`Job ${job.id} already running, skipping`);
      return;
    }

    // Execute based on job type
    switch (job.type) {
      case 'run_task':
        await this.runTask(job.task_id);
        break;
      case 'agent_prompt':
        await this.runAgentPrompt(job.agent_id, job.prompt);
        break;
      case 'maintenance_script':
        await this.runScript(job.script_path);
        break;
    }

    // Log execution
    this.logExecution(job.id, startTime, Date.now());
  }

  isJobRunning(jobId) {
    // Check active processes
    return this.db.prepare(
      'SELECT 1 FROM scheduler_logs WHERE job_id = ? AND status = "running"'
    ).get(jobId) !== undefined;
  }
}
```

### Database Schema (Scheduler)
```sql
CREATE TABLE scheduler_jobs (
  id TEXT PRIMARY KEY,
  name TEXT NOT NULL,
  project_id TEXT REFERENCES projects(id),
  job_type TEXT CHECK(job_type IN ('run_task', 'agent_prompt', 'maintenance_script')),
  -- For run_task
  task_id TEXT REFERENCES tasks(id),
  -- For agent_prompt
  agent_id TEXT REFERENCES agents(id),
  prompt TEXT,
  -- For maintenance_script
  script_path TEXT,
  -- Schedule
  cron_expression TEXT NOT NULL,
  timezone TEXT DEFAULT 'UTC',
  enabled BOOLEAN DEFAULT TRUE,
  allow_overlap BOOLEAN DEFAULT FALSE,
  timeout_seconds INTEGER DEFAULT 1800,
  max_retries INTEGER DEFAULT 3,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE scheduler_logs (
  id TEXT PRIMARY KEY,
  job_id TEXT REFERENCES scheduler_jobs(id),
  started_at DATETIME,
  ended_at DATETIME,
  status TEXT CHECK(status IN ('running', 'completed', 'failed', 'cancelled', 'skipped')),
  exit_code INTEGER,
  output TEXT,
  error_message TEXT,
  retry_count INTEGER DEFAULT 0
);
```

---

## D. WEB CHAT MODULE

### Chat UI (Per Project)
**Layout**:
```
┌─────────────────────────────────────────────────────────────┐
│  [Project: MYLARA Content]    [Agent: Claude-3.5-Sonnet]   │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ 🤖 Agent: I'll help you create content for MYLARA  │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ 👤 You: Generate a beach scene script              │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
│  ┌─────────────────────────────────────────────────────┐   │
│  │ 🤖 Agent: Here's a script idea... [streaming]      │   │
│  └─────────────────────────────────────────────────────┘   │
│                                                             │
├─────────────────────────────────────────────────────────────┤
│  Context: [Task: Beach Video] [Files: 3 selected]         │
├─────────────────────────────────────────────────────────────┤
│  [Type message...]  [📎 Attach] [Send →]                  │
└─────────────────────────────────────────────────────────────┘
```

### Context Badges
- **Project**: Always shown (current project)
- **Selected Task**: Optional (dropdown to select)
- **Selected Files**: Optional (multi-select from project files)

### Actions
- **Send output to task notes**: Append chat response to task description
- **Create task from chat**: Convert chat to new task
- **Export chat**: Save as markdown to project output directory

### Chat Memory
- Store sessions in SQLite
- Searchable history
- Export to markdown

### Database Schema (Chat)
```sql
CREATE TABLE chat_sessions (
  id TEXT PRIMARY KEY,
  project_id TEXT REFERENCES projects(id),
  agent_id TEXT REFERENCES agents(id),
  task_id TEXT REFERENCES tasks(id), -- Optional
  title TEXT,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE chat_messages (
  id TEXT PRIMARY KEY,
  session_id TEXT REFERENCES chat_sessions(id),
  role TEXT CHECK(role IN ('user', 'assistant', 'system')),
  content TEXT NOT NULL,
  attached_files TEXT, -- JSON array of file paths
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

---

## E. FILES AND OUTPUTS MODULE

### Files Tab (Per Project)
**Features**:
- Tree view of output directory
- File icons by type
- File size, modification date
- Search filenames
- Basic text search for small files (< 1MB)

### Actions
- **Open Folder**: Opens in OS file explorer
- **Copy Path**: Copies full path to clipboard
- **Attach to Task**: Links file to specific task
- **Link to Task**: Creates reference without attachment
- **Preview**: For images, text files, markdown

### Artifact Indexing
**Background Process**:
- Scans output directories periodically (every 5 min)
- Updates recent files list
- Extracts basic metadata (size, type, modified)
- **Security**: Never reads outside configured directories
- **Privacy**: Never indexes secrets or API keys

### Database Schema (Files)
```sql
CREATE TABLE file_index (
  id TEXT PRIMARY KEY,
  project_id TEXT REFERENCES projects(id),
  file_path TEXT NOT NULL,
  file_name TEXT,
  file_type TEXT,
  file_size INTEGER,
  modified_at DATETIME,
  indexed_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  UNIQUE(project_id, file_path)
);

CREATE TABLE task_files (
  task_id TEXT REFERENCES tasks(id),
  file_path TEXT,
  relationship TEXT CHECK(relationship IN ('attachment', 'link')),
  PRIMARY KEY (task_id, file_path)
);
```

---

## F. GLOBAL DASHBOARD (HOME SCREEN)

### Widgets
1. **Active Tasks**: Count + list across all projects
2. **Next Scheduled Runs**: Upcoming cron jobs (next 24h)
3. **Recent Completions**: Last 5 completed tasks
4. **Projects with Blockers**: Projects with blocked tasks
5. **Quick Stats**: Tasks by status, agents active today

### Quick Create Buttons
- New Project
- New Task
- New Scheduler Job

### Command Palette (Ctrl+K)
**Commands**:
- Jump to project: Type project name
- Create task: Quick create with project pre-selected
- Run task: Search and execute
- Open output folder: Search projects

---

## G. INTEGRATION: RUNNING OPENCLAW

### Adapter Layer Architecture
```
┌─────────────────────────────────────────────┐
│         OPENCLAW RUNNER SERVICE            │
├─────────────────────────────────────────────────────────────┤
│  Mode 1: Stub Mode (Development)           │
│  - Simulates OpenClaw runs                 │
│  - Writes fake logs                        │
│  - For UI testing                          │
├─────────────────────────────────────────────┤
│  Mode 2: Real Integration                  │
│  - Spawns OpenClaw CLI as child process    │
│  - Streams stdout/stderr to WebSocket      │
│  - Saves logs to disk                      │
│  - Validates all paths                     │
└─────────────────────────────────────────────┘
```

### Configuration
```json
{
  "openclaw_integration": {
    "mode": "real", // or "stub"
    "cli_path": "/opt/homebrew/bin/openclaw",
    "default_working_directory": "~/.openclaw/workspace",
    "allowed_project_roots": [
      "~/.openclaw/workspace",
      "~/Projects"
    ],
    "max_concurrent_runs": 3,
    "default_timeout": 300
  }
}
```

### Execution Flow
```javascript
class OpenClawRunner {
  async runTask(task, options) {
    // 1. Validate paths
    if (!this.isPathAllowed(task.output_folder)) {
      throw new Error('Path not in allowlist');
    }

    // 2. Prepare environment
    const env = {
      ...process.env,
      OPENCLAW_PROJECT: task.project_id,
      OPENCLAW_TASK: task.id,
      ...this.loadProjectEnvVars(task.project_id)
    };

    // 3. Spawn process
    const child = spawn(this.config.cli_path, [
      'run',
      '--agent', task.assignee_agent_id,
      '--prompt', task.description,
      '--output', task.output_folder
    ], {
      cwd: task.working_directory,
      env: env,
      timeout: options.timeout || this.config.default_timeout
    });

    // 4. Stream to WebSocket
    child.stdout.on('data', (data) => {
      this.webSocket.broadcast(`task:${task.id}`, {
        type: 'stdout',
        data: data.toString()
      });
    });

    child.stderr.on('data', (data) => {
      this.webSocket.broadcast(`task:${task.id}`, {
        type: 'stderr', 
        data: data.toString()
      });
    });

    // 5. Save to log file
    const logStream = fs.createWriteStream(
      path.join(task.output_folder, 'logs', `${task.id}_${Date.now()}.log`)
    );
    child.stdout.pipe(logStream);
    child.stderr.pipe(logStream);

    // 6. Wait for completion
    return new Promise((resolve, reject) => {
      child.on('close', (code) => {
        logStream.end();
        resolve({ exitCode: code });
      });
      
      child.on('error', (err) => {
        logStream.end();
        reject(err);
      });
    });
  }

  isPathAllowed(filePath) {
    const resolved = path.resolve(filePath);
    return this.config.allowed_project_roots.some(root => 
      resolved.startsWith(path.resolve(root))
    );
  }
}
```

---

## H. SECURITY AND PRIVACY

### Local Only by Default
- Backend binds to `127.0.0.1` (localhost only)
- No external exposure
- Optional: Add basic auth for LAN access

### Path Validation
```javascript
// Strict path validation
function validatePath(inputPath, allowedRoots) {
  const resolved = path.resolve(inputPath);
  
  // Prevent path traversal
  if (resolved.includes('..')) {
    throw new Error('Path traversal not allowed');
  }
  
  // Must be within allowed roots
  const isAllowed = allowedRoots.some(root => 
    resolved.startsWith(path.resolve(root))
  );
  
  if (!isAllowed) {
    throw new Error('Path outside allowed directories');
  }
  
  return resolved;
}
```

### Secrets Handling
**DO NOT** store API keys in SQLite in plain text.

**Approach**:
```javascript
// Reference environment variables
{
  "project_id": "proj_123",
  "env_vars": {
    "OPENAI_API_KEY": "${OPENAI_API_KEY}", // Reference, not value
    "ELEVENLABS_KEY": "${ELEVENLABS_API_KEY}"
  }
}

// At runtime, resolve from process.env
function resolveEnvVar(reference) {
  const match = reference.match(/^\$\{(.+)\}$/);
  if (match) {
    const value = process.env[match[1]];
    if (!value) {
      throw new Error(`Environment variable ${match[1]} not set`);
    }
    return value;
  }
  return reference;
}
```

**Settings Page**:
- Shows which env vars are required per project
- Highlights missing variables
- Links to documentation on how to set

---

## IMPLEMENTATION TIMELINE

### Phase 1: Foundation (Week 1)
- [ ] React + TypeScript + Tailwind setup
- [ ] Node.js + Express + SQLite backend
- [ ] WebSocket server
- [ ] OpenClaw config reader
- [ ] Basic auth middleware

### Phase 2: Core Modules (Week 2-3)
- [ ] Projects CRUD
- [ ] Tasks board with kanban
- [ ] Agents index page
- [ ] File browser with OS integration

### Phase 3: Advanced Features (Week 4)
- [ ] Scheduler with node-cron
- [ ] Chat interface
- [ ] Task execution (OpenClaw runner)
- [ ] Global dashboard

### Phase 4: Polish (Week 5)
- [ ] Dark theme (mission control aesthetic)
- [ ] Command palette
- [ ] Docker Compose
- [ ] Documentation

---

## TECH STACK SUMMARY

| Layer | Technology |
|-------|-----------|
| Frontend | React 18 + TypeScript + Tailwind CSS + Vite |
| State Management | Zustand or React Query |
| Backend | Node.js 20 + Express + TypeScript |
| Database | SQLite (better-sqlite3) |
| ORM | Drizzle ORM |
| Real-time | Socket.io (WebSocket) |
| Scheduler | node-cron |
| Testing | Vitest + React Testing Library |
| Packaging | Docker Compose + npm scripts |

---

## NEXT STEPS

1. **Decision**: Proceed with this spec?
2. **Priority**: Which module first? (Tasks, Chat, Scheduler, Files?)
3. **Stub Mode**: Start with fake OpenClaw integration for UI development?
4. **Database**: Use Drizzle ORM migrations?

**Ready to implement when you say "start".**
