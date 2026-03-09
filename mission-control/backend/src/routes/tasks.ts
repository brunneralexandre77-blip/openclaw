import { Router } from 'express';
import { db } from '../db/index.js';
import { tasks, taskRuns, taskDeliverables, taskLinks } from '../db/schema.js';
import { eq, desc } from 'drizzle-orm';
import { z } from 'zod';

const router = Router();

const createTaskSchema = z.object({
  projectId: z.string(),
  title: z.string().min(1),
  description: z.string().optional(),
  type: z.enum(['plan', 'build', 'ops']),
  priority: z.enum(['low', 'medium', 'high', 'urgent']).default('medium'),
  status: z.enum(['backlog', 'planned', 'in-progress', 'blocked', 'done']).default('backlog'),
  dueDate: z.string().datetime().optional(),
  assigneeAgentId: z.string().optional(),
  outputFolder: z.string().optional(),
  deliverables: z.array(z.object({
    description: z.string(),
  })).optional(),
});

// GET /api/tasks - List tasks (with optional project filter)
router.get('/', async (req, res) => {
  try {
    const { projectId, status } = req.query;
    
    let query = db.query.tasks.findMany({
      orderBy: [desc(tasks.updatedAt)],
    });
    
    // Apply filters
    if (projectId) {
      query = db.query.tasks.findMany({
        where: eq(tasks.projectId, projectId as string),
        orderBy: [desc(tasks.updatedAt)],
      });
    }
    
    const allTasks = await query;
    res.json(allTasks);
  } catch (error) {
    console.error('Error fetching tasks:', error);
    res.status(500).json({ error: 'Failed to fetch tasks' });
  }
});

// POST /api/tasks - Create task
router.post('/', async (req, res) => {
  try {
    const data = createTaskSchema.parse(req.body);
    const { deliverables, ...taskData } = data;
    
    const [task] = await db.insert(tasks).values({
      ...taskData,
      dueDate: data.dueDate ? new Date(data.dueDate) : undefined,
    }).returning();
    
    // Create deliverables if provided
    if (deliverables && deliverables.length > 0) {
      await db.insert(taskDeliverables).values(
        deliverables.map(d => ({
          taskId: task.id,
          description: d.description,
        }))
      );
    }
    
    res.status(201).json(task);
  } catch (error) {
    if (error instanceof z.ZodError) {
      res.status(400).json({ error: 'Invalid input', details: error.errors });
    } else {
      console.error('Error creating task:', error);
      res.status(500).json({ error: 'Failed to create task' });
    }
  }
});

// GET /api/tasks/:id - Get task details
router.get('/:id', async (req, res) => {
  try {
    const task = await db.query.tasks.findFirst({
      where: eq(tasks.id, req.params.id),
      with: {
        deliverables: true,
        links: true,
      },
    });
    
    if (!task) {
      return res.status(404).json({ error: 'Task not found' });
    }
    
    // Get recent runs
    const runs = await db.query.taskRuns.findMany({
      where: eq(taskRuns.taskId, req.params.id),
      orderBy: [desc(taskRuns.createdAt)],
      limit: 10,
    });
    
    res.json({ ...task, runs });
  } catch (error) {
    console.error('Error fetching task:', error);
    res.status(500).json({ error: 'Failed to fetch task' });
  }
});

// PUT /api/tasks/:id - Update task
router.put('/:id', async (req, res) => {
  try {
    const data = createTaskSchema.partial().parse(req.body);
    
    const [task] = await db
      .update(tasks)
      .set({
        ...data,
        dueDate: data.dueDate ? new Date(data.dueDate) : undefined,
        updatedAt: new Date(),
      })
      .where(eq(tasks.id, req.params.id))
      .returning();
    
    if (!task) {
      return res.status(404).json({ error: 'Task not found' });
    }
    
    res.json(task);
  } catch (error) {
    if (error instanceof z.ZodError) {
      res.status(400).json({ error: 'Invalid input', details: error.errors });
    } else {
      console.error('Error updating task:', error);
      res.status(500).json({ error: 'Failed to update task' });
    }
  }
});

// DELETE /api/tasks/:id - Delete task
router.delete('/:id', async (req, res) => {
  try {
    const result = await db
      .delete(tasks)
      .where(eq(tasks.id, req.params.id))
      .returning();
    
    if (result.length === 0) {
      return res.status(404).json({ error: 'Task not found' });
    }
    
    res.json({ message: 'Task deleted' });
  } catch (error) {
    console.error('Error deleting task:', error);
    res.status(500).json({ error: 'Failed to delete task' });
  }
});

// POST /api/tasks/:id/run - Execute task
router.post('/:id/run', async (req, res) => {
  try {
    const task = await db.query.tasks.findFirst({
      where: eq(tasks.id, req.params.id),
    });
    
    if (!task) {
      return res.status(404).json({ error: 'Task not found' });
    }
    
    // Update status to in-progress
    await db
      .update(tasks)
      .set({ status: 'in-progress', updatedAt: new Date() })
      .where(eq(tasks.id, req.params.id));
    
    // Run task (stub mode for now)
    const run = await req.app.locals.openclawRunner.runTask(task);
    
    res.json({ runId: run.id, status: 'started' });
  } catch (error) {
    console.error('Error running task:', error);
    res.status(500).json({ error: 'Failed to run task' });
  }
});

// GET /api/tasks/:id/runs - Get task execution history
router.get('/:id/runs', async (req, res) => {
  try {
    const runs = await db.query.taskRuns.findMany({
      where: eq(taskRuns.taskId, req.params.id),
      orderBy: [desc(taskRuns.createdAt)],
    });
    
    res.json(runs);
  } catch (error) {
    console.error('Error fetching runs:', error);
    res.status(500).json({ error: 'Failed to fetch runs' });
  }
});

// GET /api/runs/:runId/logs - Get run logs (SSE streaming)
router.get('/:runId/logs', async (req, res) => {
  try {
    const run = await db.query.taskRuns.findFirst({
      where: eq(taskRuns.id, req.params.runId),
    });
    
    if (!run || !run.logFilePath) {
      return res.json({ logs: [] });
    }
    
    // Read log file
    const fs = await import('fs');
    if (!fs.existsSync(run.logFilePath)) {
      return res.json({ logs: [] });
    }
    
    const logs = fs.readFileSync(run.logFilePath, 'utf-8');
    res.json({ logs: logs.split('\n').filter(Boolean) });
  } catch (error) {
    console.error('Error fetching logs:', error);
    res.status(500).json({ error: 'Failed to fetch logs' });
  }
});

export { router as tasksRouter };
