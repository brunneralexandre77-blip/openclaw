// Nouga Dashboard API Server
// Serves agent status, tasks, and real-time updates

const express = require('express');
const http = require('http');
const { Server } = require('socket.io');
const fs = require('fs');
const path = require('path');
const { execSync } = require('child_process');

const app = express();
const server = http.createServer(app);
const io = new Server(server, {
  cors: {
    origin: "*",
    methods: ["GET", "POST"]
  }
});

const PORT = process.env.PORT || 5001;

// Middleware
app.use(express.json());
app.use((req, res, next) => {
  res.header('Access-Control-Allow-Origin', '*');
  res.header('Access-Control-Allow-Headers', 'Origin, X-Requested-With, Content-Type, Accept');
  next();
});

// Helper: Get agent data from filesystem
function getAgents() {
  const agentsDir = '/Users/milfred/.openclaw/agents';
  const agents = [];
  
  try {
    const dirs = fs.readdirSync(agentsDir, { withFileTypes: true });
    for (const dir of dirs) {
      if (dir.isDirectory()) {
        const agentId = dir.name;
        const identityPath = path.join(agentsDir, agentId, 'IDENTITY.md');
        const soulPath = path.join(agentsDir, agentId, 'SOUL.md');
        
        let name = agentId;
        let role = 'Agent';
        let status = 'offline';
        
        // Try to read identity
        if (fs.existsSync(identityPath)) {
          const identity = fs.readFileSync(identityPath, 'utf-8');
          const nameMatch = identity.match(/Name:\s*(.+)/);
          const roleMatch = identity.match(/Role:\s*(.+)/);
          if (nameMatch) name = nameMatch[1].trim();
          if (roleMatch) role = roleMatch[1].trim();
        }
        
        // Check if agent is running
        try {
          const result = execSync(`ps aux | grep "${agentId}" | grep -v grep`, { encoding: 'utf-8', stdio: 'pipe' });
          if (result) status = 'online';
        } catch (e) {
          status = 'offline';
        }
        
        agents.push({
          id: agentId,
          name,
          role,
          status,
          avatar: name.charAt(0).toUpperCase(),
          currentTask: null,
          pendingTasks: [],
          completedTasks: []
        });
      }
    }
  } catch (err) {
    console.error('Error reading agents:', err.message);
  }
  
  return agents;
}

// Helper: Get active sessions/tasks
function getActiveTasks() {
  const tasks = [];
  
  // Check for active acpx/Claude sessions
  try {
    const result = execSync('ps aux | grep "acpx" | grep -v grep', { encoding: 'utf-8', stdio: 'pipe' });
    const lines = result.trim().split('\n');
    for (const line of lines) {
      const parts = line.trim().split(/\s+/);
      const cmd = parts.slice(10).join(' ');
      if (cmd.includes('claude')) {
        tasks.push({
          id: `claude-${parts[1]}`,
          title: 'Claude Task',
          description: cmd.substring(0, 100),
          status: 'in-progress',
          agent: 'claude',
          startedAt: new Date().toISOString(),
          type: 'coding'
        });
      }
    }
  } catch (e) {
    // No active acpx sessions
  }
  
  // Check for running antfarm workflows
  try {
    const dbPath = '/Users/milfred/.openclaw/workspace/antfarm/antfarm.db';
    if (fs.existsSync(dbPath)) {
      // Would query SQLite here if better-sqlite3 was installed
      tasks.push({
        id: 'antfarm-check',
        title: 'Antfarm Workflow Check',
        description: 'Checking antfarm status',
        status: 'pending',
        agent: 'system',
        type: 'workflow'
      });
    }
  } catch (e) {}
  
  return tasks;
}

// Helper: Get cron jobs
function getCronJobs() {
  const jobs = [];
  
  try {
    // Check user crontab
    const result = execSync('crontab -l 2>/dev/null || echo "no crontab"', { encoding: 'utf-8' });
    if (result && !result.includes('no crontab')) {
      const lines = result.split('\n');
      let id = 0;
      for (const line of lines) {
        if (line.trim() && !line.startsWith('#')) {
          jobs.push({
            id: `cron-${id++}`,
            schedule: line.substring(0, line.indexOf(' ')),
            command: line.substring(line.indexOf(' ') + 1),
            enabled: true,
            lastRun: null,
            nextRun: null
          });
        }
      }
    }
  } catch (e) {}
  
  // Check for launchd jobs (macOS)
  try {
    const result = execSync('ls ~/Library/LaunchAgents/ 2>/dev/null | grep -E "openclaw|nouga" || true', { encoding: 'utf-8' });
    if (result.trim()) {
      jobs.push({
        id: 'launchd-openclaw',
        schedule: 'system',
        command: 'OpenClaw background jobs',
        enabled: true,
        type: 'launchd'
      });
    }
  } catch (e) {}
  
  return jobs;
}

// API Routes

// Health check
app.get('/api/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

// Auth status check
app.get('/api/auth/status', (req, res) => {
  res.json({
    success: true,
    data: {
      authenticated: true,
      user: {
        id: 'alex',
        name: 'Alex Brunner',
        email: 'brunneralexandre77@gmail.com'
      }
    }
  });
});

// Auth login
app.post('/api/auth/login', (req, res) => {
  const { email } = req.body;
  res.json({
    success: true,
    data: {
      authenticated: true,
      user: {
        id: 'alex',
        name: 'Alex Brunner',
        email: email || 'brunneralexandre77@gmail.com'
      }
    }
  });
});

// Get all agents
app.get('/api/agents', (req, res) => {
  const agents = getAgents();
  const tasks = getActiveTasks();
  
  // Attach current tasks to agents
  for (const agent of agents) {
    agent.currentTask = tasks.find(t => t.agent === agent.id) || null;
    agent.pendingTasks = tasks.filter(t => t.agent === agent.id && t.status === 'pending');
    agent.completedTasks = []; // Would load from history
  }
  
  res.json(agents);
});

// Get specific agent
app.get('/api/agents/:id', (req, res) => {
  const agents = getAgents();
  const agent = agents.find(a => a.id === req.params.id);
  if (agent) {
    res.json(agent);
  } else {
    res.status(404).json({ error: 'Agent not found' });
  }
});

// Get all tasks
app.get('/api/tasks', (req, res) => {
  const tasks = getActiveTasks();
  res.json(tasks);
});

// Get cron jobs
app.get('/api/cron', (req, res) => {
  const jobs = getCronJobs();
  res.json(jobs);
});

// Auth status
app.get('/api/auth/status', (req, res) => {
  res.json({
    success: true,
    data: {
      authenticated: true,
      user: {
        id: 'alex',
        name: 'Alex Brunner',
        email: 'brunneralexandre77@gmail.com'
      }
    }
  });
});

// Auth login
app.post('/api/auth/login', (req, res) => {
  const { email } = req.body;
  res.json({
    success: true,
    data: {
      authenticated: true,
      email: email || 'brunneralexandre77@gmail.com'
    }
  });
});

// Get workflows (from antfarm)
app.get('/api/workflows', (req, res) => {
  const workflows = [
    { id: 'bug-fix', name: 'Bug Triage & Fix', status: 'active' },
    { id: 'feature-dev', name: 'Feature Development', status: 'active' },
    { id: 'security-audit', name: 'Security Audit', status: 'active' }
  ];
  res.json(workflows);
});

// ── Antfarm proxy endpoints ────────────────────────────────────────────────────

// Proxy antfarm runs from localhost:3333
app.get('/api/antfarm/runs', async (req, res) => {
  try {
    const resp = await fetch('http://localhost:3333/api/runs');
    if (!resp.ok) throw new Error(`antfarm API returned ${resp.status}`);
    const data = await resp.json();
    res.json({ success: true, data });
  } catch (e) {
    res.status(500).json({ success: false, error: e.message });
  }
});

// Proxy antfarm workflow definitions from localhost:3333
app.get('/api/antfarm/workflows', async (req, res) => {
  try {
    const resp = await fetch('http://localhost:3333/api/workflows');
    if (!resp.ok) throw new Error(`antfarm API returned ${resp.status}`);
    const data = await resp.json();
    res.json({ success: true, data });
  } catch (e) {
    res.status(500).json({ success: false, error: e.message });
  }
});

// Start a new antfarm workflow run via CLI
app.post('/api/antfarm/start', (req, res) => {
  const { workflow, task } = req.body;
  if (!workflow || !task) {
    return res.status(400).json({ success: false, error: 'workflow and task required' });
  }
  // Whitelist workflow names to prevent injection
  const ALLOWED = ['bug-fix', 'feature-dev', 'security-audit'];
  if (!ALLOWED.includes(workflow)) {
    return res.status(400).json({ success: false, error: 'unknown workflow' });
  }
  try {
    const safeTask = task.replace(/"/g, '\\"').substring(0, 500);
    execSync(`antfarm workflow run ${workflow} "${safeTask}"`, {
      timeout: 15000,
      env: { ...process.env }
    });
    res.json({ success: true });
  } catch (e) {
    res.status(500).json({ success: false, error: e.message.substring(0, 200) });
  }
});

// WebSocket connection
io.on('connection', (socket) => {
  console.log('Client connected:', socket.id);
  
  // Send initial data
  socket.emit('agents', getAgents());
  socket.emit('tasks', getActiveTasks());
  
  // Handle subscriptions
  socket.on('subscribe', (data) => {
    console.log('Subscription:', data);
    if (data.rooms) {
      for (const room of data.rooms) {
        socket.join(room);
      }
    }
  });
  
  socket.on('disconnect', () => {
    console.log('Client disconnected:', socket.id);
  });
});

// Broadcast updates every 30 seconds
setInterval(() => {
  const agents = getAgents();
  const tasks = getActiveTasks();
  
  io.emit('agents_updated', agents);
  io.emit('tasks_updated', tasks);
  
  console.log('Broadcast update:', new Date().toISOString());
}, 30000);

// Start server
server.listen(PORT, '0.0.0.0', () => {
  console.log(`🚀 Nouga API Server running on http://0.0.0.0:${PORT}`);
  console.log(`📊 API endpoints:`);
  console.log(`   - GET /api/health`);
  console.log(`   - GET /api/agents`);
  console.log(`   - GET /api/tasks`);
  console.log(`   - GET /api/cron`);
  console.log(`   - GET /api/workflows`);
  console.log(`   - GET /api/auth/status`);
  console.log(`   - POST /api/auth/login`);
  console.log(`🔌 WebSocket ready for real-time updates`);
});
