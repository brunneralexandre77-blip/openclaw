import { Router } from 'express';
import { db } from '../db/index.js';
import { schedulerJobs, schedulerLogs } from '../db/schema.js';
import { eq, desc } from 'drizzle-orm';
import cron from 'node-cron';
import { z } from 'zod';

const router = Router();

const createJobSchema = z.object({
  name: z.string().min(1),
  projectId: z.string(),
  jobType: z.enum(['run_task', 'agent_prompt', 'maintenance_script']),
  taskId: z.string().optional(),
  agentId: z.string().optional(),
  prompt: z.string().optional(),
  scriptPath: z.string().optional(),
  cronExpression: z.string().refine((val) => cron.validate(val), {
    message: 'Invalid cron expression',
  }),
  timezone: z.string().default('UTC'),
  allowOverlap: z.boolean().default(false),
  timeoutSeconds: z.number().default(1800),
  maxRetries: z.number().default(3),
});

// GET /api/scheduler/jobs - List all jobs
router.get('/jobs', async (_req, res) => {
  try {
    const jobs = await db.query.schedulerJobs.findMany({
      orderBy: [desc(schedulerJobs.createdAt)],
      with: {
        project: true,
      },
    });
    
    // Get last run status for each job
    const jobsWithStatus = await Promise.all(
      jobs.map(async (job) => {
        const lastLog = await db.query.schedulerLogs.findFirst({
          where: eq(schedulerLogs.jobId, job.id),
          orderBy: [desc(schedulerLogs.startedAt)],
        });
        
        return {
          ...job,
          lastRun: lastLog || null,
        };
      })
    );
    
    res.json(jobsWithStatus);
  } catch (error) {
    console.error('Error fetching jobs:', error);
    res.status(500).json({ error: 'Failed to fetch jobs' });
  }
});

// POST /api/scheduler/jobs - Create job
router.post('/jobs', async (req, res) => {
  try {
    const data = createJobSchema.parse(req.body);
    
    const [job] = await db.insert(schedulerJobs).values({
      ...data,
      enabled: true,
    }).returning();
    
    // Schedule the job
    req.app.locals.scheduler.scheduleJob(job as any);
    
    res.status(201).json(job);
  } catch (error) {
    if (error instanceof z.ZodError) {
      res.status(400).json({ error: 'Invalid input', details: error.errors });
    } else {
      console.error('Error creating job:', error);
      res.status(500).json({ error: 'Failed to create job' });
    }
  }
});

// PUT /api/scheduler/jobs/:id - Update job
router.put('/jobs/:id', async (req, res) => {
  try {
    const data = createJobSchema.partial().parse(req.body);
    
    const [job] = await db
      .update(schedulerJobs)
      .set({
        ...data,
        updatedAt: new Date(),
      })
      .where(eq(schedulerJobs.id, req.params.id))
      .returning();
    
    if (!job) {
      return res.status(404).json({ error: 'Job not found' });
    }
    
    // Restart job if enabled
    if (job.enabled) {
      req.app.locals.scheduler.restartJob(job.id);
    }
    
    res.json(job);
  } catch (error) {
    if (error instanceof z.ZodError) {
      res.status(400).json({ error: 'Invalid input', details: error.errors });
    } else {
      console.error('Error updating job:', error);
      res.status(500).json({ error: 'Failed to update job' });
    }
  }
});

// DELETE /api/scheduler/jobs/:id - Delete job
router.delete('/jobs/:id', async (req, res) => {
  try {
    // Stop the job first
    req.app.locals.scheduler.stopJob(req.params.id);
    
    const result = await db
      .delete(schedulerJobs)
      .where(eq(schedulerJobs.id, req.params.id))
      .returning();
    
    if (result.length === 0) {
      return res.status(404).json({ error: 'Job not found' });
    }
    
    res.json({ message: 'Job deleted' });
  } catch (error) {
    console.error('Error deleting job:', error);
    res.status(500).json({ error: 'Failed to delete job' });
  }
});

// POST /api/scheduler/jobs/:id/toggle - Enable/disable job
router.post('/jobs/:id/toggle', async (req, res) => {
  try {
    const job = await db.query.schedulerJobs.findFirst({
      where: eq(schedulerJobs.id, req.params.id),
    });
    
    if (!job) {
      return res.status(404).json({ error: 'Job not found' });
    }
    
    const newEnabled = !job.enabled;
    
    await db
      .update(schedulerJobs)
      .set({ enabled: newEnabled })
      .where(eq(schedulerJobs.id, req.params.id));
    
    if (newEnabled) {
      req.app.locals.scheduler.scheduleJob(job as any);
    } else {
      req.app.locals.scheduler.stopJob(job.id);
    }
    
    res.json({ enabled: newEnabled });
  } catch (error) {
    console.error('Error toggling job:', error);
    res.status(500).json({ error: 'Failed to toggle job' });
  }
});

// POST /api/scheduler/jobs/:id/run - Run now
router.post('/jobs/:id/run', async (req, res) => {
  try {
    const job = await db.query.schedulerJobs.findFirst({
      where: eq(schedulerJobs.id, req.params.id),
    });
    
    if (!job) {
      return res.status(404).json({ error: 'Job not found' });
    }
    
    // Execute immediately (don't wait)
    req.app.locals.scheduler.runJobNow(job.id);
    
    res.json({ message: 'Job started', jobId: job.id });
  } catch (error) {
    console.error('Error running job:', error);
    res.status(500).json({ error: 'Failed to run job' });
  }
});

// GET /api/scheduler/jobs/:id/logs - Get execution logs
router.get('/jobs/:id/logs', async (req, res) => {
  try {
    const logs = await db.query.schedulerLogs.findMany({
      where: eq(schedulerLogs.jobId, req.params.id),
      orderBy: [desc(schedulerLogs.startedAt)],
      limit: 50,
    });
    
    res.json(logs);
  } catch (error) {
    console.error('Error fetching logs:', error);
    res.status(500).json({ error: 'Failed to fetch logs' });
  }
});

export { router as schedulerRouter };
