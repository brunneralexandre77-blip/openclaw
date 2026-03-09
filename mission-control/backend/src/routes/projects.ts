import { Router } from 'express';
import { db } from '../db/index.js';
import { projects, tasks } from '../db/schema.js';
import { eq } from 'drizzle-orm';
import { z } from 'zod';

const router = Router();

const createProjectSchema = z.object({
  name: z.string().min(1),
  description: z.string().optional(),
  rootPath: z.string().min(1),
  outputPath: z.string().min(1),
  gitUrl: z.string().optional(),
  operationsCadence: z.string().optional(),
});

// GET /api/projects - List all projects
router.get('/', async (_req, res) => {
  try {
    const allProjects = await db.query.projects.findMany({
      orderBy: (projects, { desc }) => [desc(projects.createdAt)],
    });
    
    // Get task counts for each project
    const projectsWithStats = await Promise.all(
      allProjects.map(async (project) => {
        const taskCounts = await db
          .select({ status: tasks.status, count: db.fn.count() })
          .from(tasks)
          .where(eq(tasks.projectId, project.id))
          .groupBy(tasks.status);
        
        return {
          ...project,
          stats: {
            total: taskCounts.reduce((sum, t) => sum + (t.count as number), 0),
            byStatus: Object.fromEntries(taskCounts.map(t => [t.status, t.count])),
          },
        };
      })
    );
    
    res.json(projectsWithStats);
  } catch (error) {
    console.error('Error fetching projects:', error);
    res.status(500).json({ error: 'Failed to fetch projects' });
  }
});

// POST /api/projects - Create project
router.post('/', async (req, res) => {
  try {
    const data = createProjectSchema.parse(req.body);
    
    const [project] = await db.insert(projects).values(data).returning();
    
    // Start file indexing for this project
    req.app.locals.fileIndex.startIndexing(project.id, project.outputPath);
    
    res.status(201).json(project);
  } catch (error) {
    if (error instanceof z.ZodError) {
      res.status(400).json({ error: 'Invalid input', details: error.errors });
    } else {
      console.error('Error creating project:', error);
      res.status(500).json({ error: 'Failed to create project' });
    }
  }
});

// GET /api/projects/:id - Get project details
router.get('/:id', async (req, res) => {
  try {
    const project = await db.query.projects.findFirst({
      where: eq(projects.id, req.params.id),
    });
    
    if (!project) {
      return res.status(404).json({ error: 'Project not found' });
    }
    
    // Get recent tasks
    const recentTasks = await db.query.tasks.findMany({
      where: eq(tasks.projectId, req.params.id),
      orderBy: (tasks, { desc }) => [desc(tasks.updatedAt)],
      limit: 5,
    });
    
    // Get assigned agents
    const agentAssignments = await db.query.projectAgents.findMany({
      where: eq(projectAgents.projectId, req.params.id),
      with: {
        agent: true,
      },
    });
    
    res.json({
      ...project,
      recentTasks,
      agents: agentAssignments,
    });
  } catch (error) {
    console.error('Error fetching project:', error);
    res.status(500).json({ error: 'Failed to fetch project' });
  }
});

// PUT /api/projects/:id - Update project
router.put('/:id', async (req, res) => {
  try {
    const data = createProjectSchema.partial().parse(req.body);
    
    const [project] = await db
      .update(projects)
      .set({ ...data, updatedAt: new Date() })
      .where(eq(projects.id, req.params.id))
      .returning();
    
    if (!project) {
      return res.status(404).json({ error: 'Project not found' });
    }
    
    res.json(project);
  } catch (error) {
    if (error instanceof z.ZodError) {
      res.status(400).json({ error: 'Invalid input', details: error.errors });
    } else {
      console.error('Error updating project:', error);
      res.status(500).json({ error: 'Failed to update project' });
    }
  }
});

// DELETE /api/projects/:id - Delete project
router.delete('/:id', async (req, res) => {
  try {
    // Stop file indexing
    req.app.locals.fileIndex.stopIndexing(req.params.id);
    
    const result = await db
      .delete(projects)
      .where(eq(projects.id, req.params.id))
      .returning();
    
    if (result.length === 0) {
      return res.status(404).json({ error: 'Project not found' });
    }
    
    res.json({ message: 'Project deleted' });
  } catch (error) {
    console.error('Error deleting project:', error);
    res.status(500).json({ error: 'Failed to delete project' });
  }
});

export { router as projectsRouter };
