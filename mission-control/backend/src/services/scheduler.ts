import cron from 'node-cron';
import { Server } from 'socket.io';
import * as schema from '../db/schema.js';
import { eq, and } from 'drizzle-orm';
import { drizzle } from 'drizzle-orm/better-sqlite3';
import Database from 'better-sqlite3';
import path from 'path';
import { OpenClawRunner } from './openclawRunner.js';

interface SchedulerJob {
  id: string;
  name: string;
  projectId: string;
  jobType: 'run_task' | 'agent_prompt' | 'maintenance_script';
  taskId: string | null;
  agentId: string | null;
  prompt: string | null;
  scriptPath: string | null;
  cronExpression: string;
  timezone: string;
  enabled: boolean;
  allowOverlap: boolean;
  timeoutSeconds: number;
  maxRetries: number;
}

export class SchedulerService {
  private jobs: Map<string, cron.ScheduledTask> = new Map();
  private runningJobs: Set<string> = new Set();
  private db: ReturnType<typeof drizzle>;

  constructor(
    private database: ReturnType<typeof drizzle>,
    private io: Server,
    private openclawRunner: OpenClawRunner
  ) {
    // Connect to DB
    const DB_PATH = path.join(process.env.HOME || '/tmp', '.openclaw', 'mission-control.db');
    const sqlite = new Database(DB_PATH);
    this.db = drizzle(sqlite);
  }

  async loadJobs() {
    console.log('Loading scheduler jobs...');
    
    const jobs = this.db.select().from(schema.schedulerJobs)
      .where(eq(schema.schedulerJobs.enabled, 1))
      .all();
    
    for (const job of jobs) {
      this.scheduleJob(job as SchedulerJob);
    }
    
    console.log(`Loaded ${jobs.length} scheduled jobs`);
  }

  scheduleJob(job: SchedulerJob) {
    // Stop existing if present
    if (this.jobs.has(job.id)) {
      this.jobs.get(job.id)!.stop();
      this.jobs.delete(job.id);
    }

    // Validate cron expression
    if (!cron.validate(job.cronExpression)) {
      console.error(`Invalid cron expression for job ${job.id}: ${job.cronExpression}`);
      return;
    }

    const task = cron.schedule(job.cronExpression, async () => {
      await this.executeJob(job);
    }, {
      scheduled: true,
      timezone: job.timezone,
    });

    this.jobs.set(job.id, task);
    console.log(`Scheduled job: ${job.name} (${job.cronExpression})`);
  }

  async executeJob(job: SchedulerJob) {
    const startTime = Date.now();
    const logId = crypto.randomUUID();

    // Check for overlapping runs
    if (!job.allowOverlap && this.runningJobs.has(job.id)) {
      console.log(`Job ${job.id} already running, skipping`);
      await this.logExecution(job.id, 'skipped', null, 'Job already running', 0);
      return;
    }

    this.runningJobs.add(job.id);

    try {
      // Log start
      await this.logExecution(job.id, 'running', null, null, 0, logId);
      
      this.io.emit('scheduler_job_started', {
        jobId: job.id,
        logId,
        startedAt: startTime,
      });

      // Execute based on type
      switch (job.jobType) {
        case 'run_task':
          if (job.taskId) {
            await this.runTaskJob(job, logId);
          }
          break;
        case 'agent_prompt':
          await this.runAgentPromptJob(job, logId);
          break;
        case 'maintenance_script':
          await this.runScriptJob(job, logId);
          break;
      }

      // Success
      const duration = Date.now() - startTime;
      await this.logExecution(job.id, 'completed', 0, null, duration, logId);
      
      this.io.emit('scheduler_job_completed', {
        jobId: job.id,
        logId,
        duration,
      });

    } catch (error: any) {
      const duration = Date.now() - startTime;
      await this.logExecution(job.id, 'failed', 1, error.message, duration, logId);
      
      this.io.emit('scheduler_job_failed', {
        jobId: job.id,
        logId,
        error: error.message,
        duration,
      });

      // Retry logic
      if (job.maxRetries > 0) {
        console.log(`Job ${job.id} failed, will retry`);
        // Implementation would schedule retry here
      }
    } finally {
      this.runningJobs.delete(job.id);
    }
  }

  private async runTaskJob(job: SchedulerJob, logId: string) {
    if (!job.taskId) return;

    const task = this.db.select().from(schema.tasks)
      .where(eq(schema.tasks.id, job.taskId))
      .get();

    if (!task) {
      throw new Error(`Task ${job.taskId} not found`);
    }

    // Execute via OpenClawRunner
    await this.openclawRunner.runTask(task as any, {
      timeout: job.timeoutSeconds * 1000,
    });
  }

  private async runAgentPromptJob(job: SchedulerJob, logId: string) {
    // For now, stub implementation
    console.log(`Running agent prompt job: ${job.name}`);
    // Would send prompt to agent and handle response
  }

  private async runScriptJob(job: SchedulerJob, logId: string) {
    // For now, stub implementation
    console.log(`Running script job: ${job.name}`);
    // Would execute script at scriptPath
  }

  async runJobNow(jobId: string): Promise<void> {
    const job = this.db.select().from(schema.schedulerJobs)
      .where(eq(schema.schedulerJobs.id, jobId))
      .get();

    if (!job) {
      throw new Error('Job not found');
    }

    await this.executeJob(job as SchedulerJob);
  }

  stopJob(jobId: string) {
    if (this.jobs.has(jobId)) {
      this.jobs.get(jobId)!.stop();
      this.jobs.delete(jobId);
      console.log(`Stopped job: ${jobId}`);
    }
  }

  restartJob(jobId: string) {
    const job = this.db.select().from(schema.schedulerJobs)
      .where(eq(schema.schedulerJobs.id, jobId))
      .get();

    if (job && job.enabled) {
      this.scheduleJob(job as SchedulerJob);
    }
  }

  private async logExecution(
    jobId: string,
    status: string,
    exitCode: number | null,
    errorMessage: string | null,
    duration: number,
    logId?: string
  ) {
    this.db.insert(schema.schedulerLogs).values({
      id: logId || crypto.randomUUID(),
      jobId,
      startedAt: new Date(Date.now() - duration),
      endedAt: new Date(),
      status: status as any,
      exitCode,
      errorMessage,
    }).run();
  }

  isJobRunning(jobId: string): boolean {
    return this.runningJobs.has(jobId);
  }
}
