import express from 'express';
import cors from 'cors';
import { createServer } from 'http';
import { Server } from 'socket.io';
import path from 'path';
import Database from 'better-sqlite3';
import { drizzle } from 'drizzle-orm/better-sqlite3';

import { runMigrations } from './db/migrate.js';
import { PlaneAPI } from './services/plane.js';
import { OpenClawRunner } from './services/openclawRunner.js';

const app = express();
const httpServer = createServer(app);
const io = new Server(httpServer, {
  cors: {
    origin: 'http://localhost:3002',
    methods: ['GET', 'POST'],
  },
});

const PORT = process.env.PORT || 3001;

// Middleware
app.use(cors());
app.use(express.json());

// Initialize services
const planeApi = new PlaneAPI({
  apiUrl: process.env.PLANE_API_URL || 'http://localhost:8080',
  apiKey: process.env.PLANE_API_KEY,
  workspaceSlug: process.env.PLANE_WORKSPACE || 'alex-corp',
});

const openclawRunner = new OpenClawRunner(
  {
    cliPath: process.env.OPENCLAW_CLI || 'openclaw',
    allowedRoots: [path.join(process.env.HOME || '/tmp', '.openclaw', 'workspace')],
    defaultOutputPath: path.join(process.env.HOME || '/tmp', '.openclaw', 'workspace', 'outputs'),
  },
  io
);

// Make services available to routes
app.locals.plane = planeApi;
app.locals.runner = openclawRunner;

// Routes will be imported here
// import { syncRouter } from './routes/sync.js';
// import { executeRouter } from './routes/execute.js';
// import { logsRouter } from './routes/logs.js';
// import { filesRouter } from './routes/files.js';
// import { chatRouter } from './routes/chat.js';
// import { schedulerRouter } from './routes/scheduler.js';

// Health check
app.get('/api/health', (_req, res) => {
  res.json({ 
    status: 'ok', 
    timestamp: new Date().toISOString(),
    planeConnected: !!planeApi,
  });
});

// Sync endpoint - pull from Plane
app.post('/api/sync', async (_req, res) => {
  try {
    const projects = await planeApi.getProjects();
    const issues = await planeApi.getIssues();
    
    // Save to database
    const dbPath = path.join(process.env.HOME || '/tmp', '.openclaw', 'mission-control-plane.db');
    const sqlite = new Database(dbPath);
    const db = drizzle(sqlite);
    
    // Clear and re-insert projects
    db.delete(planeProjects).run();
    for (const project of projects) {
      db.insert(planeProjects).values({
        id: project.id,
        name: project.name,
        identifier: project.identifier,
        description: project.description,
        workspaceSlug: 'alex-corp',
      }).run();
    }
    
    // Clear and re-insert issues
    db.delete(planeIssues).run();
    for (const issue of issues) {
      db.insert(planeIssues).values({
        id: issue.id,
        projectId: issue.project,
        sequenceId: issue.sequence_id,
        name: issue.name,
        description: issue.description,
        state: issue.state?.name || 'backlog',
        priority: issue.priority,
        assigneeId: issue.assignee?.id,
        createdAt: new Date(issue.created_at).getTime(),
        updatedAt: new Date(issue.updated_at).getTime(),
      }).run();
    }
    
    res.json({ 
      message: 'Sync completed',
      projects: projects.length,
      issues: issues.length,
    });
  } catch (error: any) {
    console.error('Sync error:', error);
    res.status(500).json({ error: error.message });
  }
});

// Get projects
app.get('/api/projects', async (_req, res) => {
  try {
    const dbPath = path.join(process.env.HOME || '/tmp', '.openclaw', 'mission-control-plane.db');
    const sqlite = new Database(dbPath);
    const db = drizzle(sqlite);
    
    const projects = db.select().from(planeProjects).all();
    res.json(projects);
  } catch (error: any) {
    res.status(500).json({ error: error.message });
  }
});

// Get issues
app.get('/api/issues', async (req, res) => {
  try {
    const { projectId } = req.query;
    
    const dbPath = path.join(process.env.HOME || '/tmp', '.openclaw', 'mission-control-plane.db');
    const sqlite = new Database(dbPath);
    const db = drizzle(sqlite);
    
    let query = db.select().from(planeIssues);
    if (projectId) {
      query = query.where(eq(planeIssues.projectId, projectId as string));
    }
    
    const issues = query.all();
    res.json(issues);
  } catch (error: any) {
    res.status(500).json({ error: error.message });
  }
});

// Execute issue
app.post('/api/issues/:issueId/execute', async (req, res) => {
  try {
    const { issueId } = req.params;
    const { agentId } = req.body;
    
    // Get issue from Plane
    const issue = await planeApi.getIssue(issueId);
    
    // Start execution
    const execution = await openclawRunner.executePlaneIssue(
      issueId,
      issue.project,
      issue.name,
      { agentId }
    );
    
    res.json({
      executionId: execution.id,
      status: 'started',
    });
  } catch (error: any) {
    console.error('Execute error:', error);
    res.status(500).json({ error: error.message });
  }
});

// Get execution history
app.get('/api/issues/:issueId/executions', async (req, res) => {
  try {
    const { issueId } = req.params;
    const history = openclawRunner.getExecutionHistory(issueId);
    res.json(history);
  } catch (error: any) {
    res.status(500).json({ error: error.message });
  }
});

// WebSocket
io.on('connection', (socket) => {
  console.log('Client connected:', socket.id);
  
  socket.on('subscribe_execution', (executionId: string) => {
    socket.join(`execution:${executionId}`);
  });
  
  socket.on('disconnect', () => {
    console.log('Client disconnected:', socket.id);
  });
});

// Import schema for sync endpoint
import { planeProjects, planeIssues } from './db/schema.js';
import { eq } from 'drizzle-orm';

// Start server
async function main() {
  try {
    runMigrations();
    
    httpServer.listen(PORT, () => {
      console.log(`
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║   🚀 Mission Control - Plane Integrated                    ║
║                                                            ║
║   Backend: http://localhost:${PORT}                          ║
║   Frontend: http://localhost:3002                          ║
║   Plane: http://localhost:3000                             ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
      `);
    });
  } catch (error) {
    console.error('Failed to start:', error);
    process.exit(1);
  }
}

main();
