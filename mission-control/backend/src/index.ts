import express from 'express';
import cors from 'cors';
import { createServer } from 'http';
import { Server } from 'socket.io';
import path from 'path';
import { db, runMigrations } from './db/index.js';
import { projectsRouter } from './routes/projects.js';
import { tasksRouter } from './routes/tasks.js';
import { agentsRouter } from './routes/agents.js';
import { schedulerRouter } from './routes/scheduler.js';
import { filesRouter } from './routes/files.js';
import { chatRouter } from './routes/chat.js';
import { settingsRouter } from './routes/settings.js';
import { SchedulerService } from './services/scheduler.js';
import { FileIndexService } from './services/fileIndex.js';
import { OpenClawRunner } from './services/openclawRunner.js';

const app = express();
const httpServer = createServer(app);
const io = new Server(httpServer, {
  cors: {
    origin: 'http://localhost:3001',
    methods: ['GET', 'POST'],
  },
});

const PORT = process.env.PORT || 3000;

// Middleware
app.use(cors());
app.use(express.json({ limit: '10mb' }));

// Initialize services
const schedulerService = new SchedulerService(db, io);
const fileIndexService = new FileIndexService([
  path.join(process.env.HOME || '/tmp', '.openclaw', 'workspace')
]);
const openclawRunner = new OpenClawRunner(
  {
    cliPath: process.env.OPENCLAW_CLI || 'openclaw',
    allowedRoots: [path.join(process.env.HOME || '/tmp', '.openclaw', 'workspace')],
  },
  io
);

// Make services available to routes
app.locals.scheduler = schedulerService;
app.locals.fileIndex = fileIndexService;
app.locals.openclawRunner = openclawRunner;
app.locals.config = {
  allowedRoots: [path.join(process.env.HOME || '/tmp', '.openclaw', 'workspace')],
};

// Routes
app.use('/api/projects', projectsRouter);
app.use('/api/tasks', tasksRouter);
app.use('/api/agents', agentsRouter);
app.use('/api/scheduler', schedulerRouter);
app.use('/api/files', filesRouter);
app.use('/api/chat', chatRouter);
app.use('/api/settings', settingsRouter);

// Health check
app.get('/api/health', (_req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

// WebSocket handling
io.on('connection', (socket) => {
  console.log('Client connected:', socket.id);

  socket.on('subscribe_task_run', (runId: string) => {
    socket.join(`run:${runId}`);
  });

  socket.on('unsubscribe_task_run', (runId: string) => {
    socket.leave(`run:${runId}`);
  });

  socket.on('send_chat_message', async (data) => {
    const { sessionId, content, agentId } = data;
    
    // Save user message
    const { chatMessages } = await import('./db/schema.js');
    await db.insert(chatMessages).values({
      sessionId,
      role: 'user',
      content,
    });

    // Broadcast to room
    io.to(`chat:${sessionId}`).emit('chat_message', {
      sessionId,
      role: 'user',
      content,
      timestamp: Date.now(),
    });

    // Stub agent response
    setTimeout(async () => {
      const response = `I received your message. This is a stub response from agent ${agentId || 'default'}.`;
      
      await db.insert(chatMessages).values({
        sessionId,
        role: 'assistant',
        content: response,
      });

      io.to(`chat:${sessionId}`).emit('chat_message', {
        sessionId,
        role: 'assistant',
        content: response,
        timestamp: Date.now(),
      });
    }, 1000);
  });

  socket.on('join_chat', (sessionId: string) => {
    socket.join(`chat:${sessionId}`);
  });

  socket.on('disconnect', () => {
    console.log('Client disconnected:', socket.id);
  });
});

// Initialize and start
async function main() {
  try {
    runMigrations();
    await schedulerService.loadJobs();
    
    httpServer.listen(PORT, () => {
      console.log(`
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║   🚀 Mission Control Backend                               ║
║                                                            ║
║   Running on http://localhost:${PORT}                        ║
║                                                            ║
║   API Endpoints:                                           ║
║   • /api/projects     - Project management                 ║
║   • /api/tasks        - Task management                    ║
║   • /api/agents       - Agent management                   ║
║   • /api/scheduler    - Cron jobs                          ║
║   • /api/files        - File browser                       ║
║   • /api/chat         - Chat sessions                      ║
║   • /api/settings     - Configuration                      ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
      `);
    });
  } catch (error) {
    console.error('Failed to start server:', error);
    process.exit(1);
  }
}

main();
