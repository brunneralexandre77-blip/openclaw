import { Router } from 'express';
import { db } from '../db/index.js';
import { chatSessions, chatMessages } from '../db/schema.js';
import { eq, desc } from 'drizzle-orm';
import { z } from 'zod';
import fs from 'fs/promises';
import path from 'path';

const router = Router();

const createSessionSchema = z.object({
  projectId: z.string(),
  agentId: z.string().optional(),
  taskId: z.string().optional(),
  title: z.string().optional(),
});

const sendMessageSchema = z.object({
  content: z.string().min(1),
  role: z.enum(['user', 'assistant']).default('user'),
});

// GET /api/projects/:projectId/chat - List chat sessions
router.get('/projects/:projectId/chat', async (req, res) => {
  try {
    const sessions = await db.query.chatSessions.findMany({
      where: eq(chatSessions.projectId, req.params.projectId),
      orderBy: [desc(chatSessions.updatedAt)],
    });
    res.json(sessions);
  } catch (error) {
    console.error('Error fetching chat sessions:', error);
    res.status(500).json({ error: 'Failed to fetch chat sessions' });
  }
});

// POST /api/projects/:projectId/chat - Create session
router.post('/projects/:projectId/chat', async (req, res) => {
  try {
    const data = createSessionSchema.parse(req.body);
    
    const [session] = await db.insert(chatSessions).values({
      ...data,
      projectId: req.params.projectId,
    }).returning();
    
    res.status(201).json(session);
  } catch (error) {
    if (error instanceof z.ZodError) {
      res.status(400).json({ error: 'Invalid input', details: error.errors });
    } else {
      console.error('Error creating chat session:', error);
      res.status(500).json({ error: 'Failed to create chat session' });
    }
  }
});

// GET /api/chat/:sessionId/messages - Get messages
router.get('/:sessionId/messages', async (req, res) => {
  try {
    const messages = await db.query.chatMessages.findMany({
      where: eq(chatMessages.sessionId, req.params.sessionId),
      orderBy: [chatMessages.createdAt],
    });
    res.json(messages);
  } catch (error) {
    console.error('Error fetching messages:', error);
    res.status(500).json({ error: 'Failed to fetch messages' });
  }
});

// POST /api/chat/:sessionId/messages - Send message (also handled by WebSocket)
router.post('/:sessionId/messages', async (req, res) => {
  try {
    const data = sendMessageSchema.parse(req.body);
    
    const [message] = await db.insert(chatMessages).values({
      sessionId: req.params.sessionId,
      ...data,
    }).returning();
    
    res.status(201).json(message);
  } catch (error) {
    if (error instanceof z.ZodError) {
      res.status(400).json({ error: 'Invalid input', details: error.errors });
    } else {
      console.error('Error sending message:', error);
      res.status(500).json({ error: 'Failed to send message' });
    }
  }
});

// POST /api/chat/:sessionId/export - Export to markdown
router.post('/:sessionId/export', async (req, res) => {
  try {
    const session = await db.query.chatSessions.findFirst({
      where: eq(chatSessions.id, req.params.sessionId),
      with: {
        messages: {
          orderBy: [chatMessages.createdAt],
        },
      },
    });

    if (!session) {
      return res.status(404).json({ error: 'Session not found' });
    }

    // Generate markdown
    let markdown = `# Chat Session: ${session.title || 'Untitled'}\n\n`;
    markdown += `**Project:** ${session.projectId}\n`;
    markdown += `**Created:** ${new Date(session.createdAt).toLocaleString()}\n\n`;
    markdown += '---\n\n';

    for (const message of session.messages || []) {
      const role = message.role === 'user' ? '**User**' : '**Assistant**';
      const time = new Date(message.createdAt).toLocaleString();
      markdown += `${role} (${time}):\n${message.content}\n\n`;
    }

    // Save to project output directory
    const project = await db.query.projects.findFirst({
      where: eq(projects.id, session.projectId),
    });

    if (project) {
      const outputPath = path.join(project.outputPath, 'chats');
      await fs.mkdir(outputPath, { recursive: true });
      
      const filename = `chat-${session.id.slice(0, 8)}-${Date.now()}.md`;
      const filePath = path.join(outputPath, filename);
      
      await fs.writeFile(filePath, markdown);
      
      res.json({ 
        message: 'Exported successfully', 
        path: filePath,
        content: markdown 
      });
    } else {
      res.json({ content: markdown });
    }
  } catch (error) {
    console.error('Error exporting chat:', error);
    res.status(500).json({ error: 'Failed to export chat' });
  }
});

// Import projects schema for export
import { projects } from '../db/schema.js';

export { router as chatRouter };
