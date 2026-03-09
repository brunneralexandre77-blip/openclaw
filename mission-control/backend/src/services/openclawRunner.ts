import { spawn, ChildProcess } from 'child_process';
import { Server } from 'socket.io';
import Database from 'better-sqlite3';
import * as schema from '../db/schema.js';
import { eq } from 'drizzle-orm';
import path from 'path';
import fs from 'fs/promises';

interface Task {
  id: string;
  projectId: string;
  description: string;
  assigneeAgentId: string | null;
  outputFolder: string | null;
}

interface TaskRun {
  id: string;
  taskId: string;
  status: 'running' | 'completed' | 'failed' | 'cancelled';
  exitCode: number | null;
  logFilePath: string;
}

interface RunnerConfig {
  cliPath: string;
  allowedRoots: string[];
}

export class OpenClawRunner {
  private activeRuns: Map<string, ChildProcess> = new Map();
  private db: ReturnType<typeof Database>;

  constructor(
    private config: RunnerConfig,
    private io: Server
  ) {
    // Connect to same DB
    const DB_PATH = path.join(process.env.HOME || '/tmp', '.openclaw', 'mission-control.db');
    this.db = new Database(DB_PATH);
  }

  async runTask(task: Task, options: { timeout?: number } = {}): Promise<TaskRun> {
    // 1. Validate output folder
    const outputFolder = task.outputFolder || path.join(process.env.HOME || '/tmp', '.openclaw', 'workspace', 'outputs', task.id);
    
    if (!this.isPathAllowed(outputFolder)) {
      throw new Error(`Output folder ${outputFolder} not in allowlist`);
    }

    // 2. Ensure output folder exists
    await fs.mkdir(outputFolder, { recursive: true });

    // 3. Pre-run scan
    const baselineFiles = await this.scanOutputFolder(outputFolder);

    // 4. Create run record
    const runId = crypto.randomUUID();
    const logFilePath = path.join(outputFolder, 'logs', `${runId}.log`);
    await fs.mkdir(path.dirname(logFilePath), { recursive: true });

    const run: TaskRun = {
      id: runId,
      taskId: task.id,
      status: 'running',
      exitCode: null,
      logFilePath,
    };

    // Insert into DB
    this.db.prepare(`
      INSERT INTO task_runs (id, task_id, started_at, status, log_file_path, baseline_files)
      VALUES (?, ?, ?, ?, ?, ?)
    `).run(
      runId,
      task.id,
      Date.now(),
      'running',
      logFilePath,
      JSON.stringify(baselineFiles)
    );

    // 5. Spawn OpenClaw process
    const args = [
      'run',
      '--task', task.id,
      '--output', outputFolder,
    ];

    if (task.assigneeAgentId) {
      args.push('--agent', task.assigneeAgentId);
    }

    // For now, use stub mode since real OpenClaw CLI may not support these flags
    // In production, this would call the actual openclaw CLI
    const isStubMode = process.env.OPENCLAW_STUB === 'true' || !this.config.cliPath.includes('openclaw');

    if (isStubMode) {
      await this.runStubMode(run, outputFolder, logFilePath, baselineFiles);
    } else {
      await this.runRealMode(run, args, outputFolder, logFilePath, baselineFiles, options.timeout);
    }

    return run;
  }

  private async runStubMode(
    run: TaskRun,
    outputFolder: string,
    logFilePath: string,
    baselineFiles: any[]
  ): Promise<void> {
    console.log(`[STUB MODE] Running task ${run.taskId}`);

    // Create a fake process that writes logs
    const logLines = [
      `[${new Date().toISOString()}] Task started: ${run.taskId}`,
      `[${new Date().toISOString()}] Agent: default`,
      `[${new Date().toISOString()}] Working directory: ${outputFolder}`,
      `[${new Date().toISOString()}] Executing...`,
      `[${new Date().toISOString()}] Processing...`,
      `[${new Date().toISOString()}] Generating output...`,
      `[${new Date().toISOString()}] Task completed successfully`,
    ];

    // Write logs gradually
    let currentLine = 0;
    const writeInterval = setInterval(async () => {
      if (currentLine >= logLines.length) {
        clearInterval(writeInterval);
        
        // Create a dummy output file
        const outputFile = path.join(outputFolder, `output_${Date.now()}.txt`);
        await fs.writeFile(outputFile, `Task output for ${run.taskId}`);

        // Post-run scan
        const producedFiles = await this.scanOutputFolder(outputFolder);
        const newFiles = producedFiles.filter(f => 
          !baselineFiles.some(b => b.path === f.path)
        );

        // Update run record
        this.db.prepare(`
          UPDATE task_runs 
          SET ended_at = ?, exit_code = ?, status = ?, produced_files = ?
          WHERE id = ?
        `).run(Date.now(), 0, 'completed', JSON.stringify(newFiles), run.id);

        // Broadcast completion
        this.io.to(`run:${run.id}`).emit('task_status_change', {
          runId: run.id,
          status: 'completed',
          exitCode: 0,
        });

        this.activeRuns.delete(run.id);
        return;
      }

      const line = logLines[currentLine];
      await fs.appendFile(logFilePath, line + '\n');

      this.io.to(`run:${run.id}`).emit('task_log', {
        runId: run.id,
        data: line,
        isError: false,
      });

      currentLine++;
    }, 500);

    // Store reference for cancellation
    this.activeRuns.set(run.id, { kill: () => clearInterval(writeInterval) } as any);
  }

  private async runRealMode(
    run: TaskRun,
    args: string[],
    outputFolder: string,
    logFilePath: string,
    baselineFiles: any[],
    timeout: number = 300000
  ): Promise<void> {
    return new Promise(async (resolve, reject) => {
      const child = spawn(this.config.cliPath, args, {
        cwd: outputFolder,
        env: {
          ...process.env,
          OPENCLAW_PROJECT: run.taskId,
          OPENCLAW_RUN: run.id,
        },
        timeout,
      });

      this.activeRuns.set(run.id, child);

      // Create log file stream
      const logStream = await fs.open(logFilePath, 'w');

      child.stdout.on('data', async (data) => {
        const line = data.toString();
        await logStream.write(line);
        
        this.io.to(`run:${run.id}`).emit('task_log', {
          runId: run.id,
          data: line,
          isError: false,
        });
      });

      child.stderr.on('data', async (data) => {
        const line = data.toString();
        await logStream.write(line);
        
        this.io.to(`run:${run.id}`).emit('task_log', {
          runId: run.id,
          data: line,
          isError: true,
        });
      });

      child.on('close', async (code) => {
        await logStream.close();
        this.activeRuns.delete(run.id);

        // Post-run scan
        const producedFiles = await this.scanOutputFolder(outputFolder);
        const newFiles = producedFiles.filter(f => 
          !baselineFiles.some(b => b.path === f.path)
        );

        const status = code === 0 ? 'completed' : 'failed';

        // Update DB
        this.db.prepare(`
          UPDATE task_runs 
          SET ended_at = ?, exit_code = ?, status = ?, produced_files = ?
          WHERE id = ?
        `).run(Date.now(), code, status, JSON.stringify(newFiles), run.id);

        this.io.to(`run:${run.id}`).emit('task_status_change', {
          runId: run.id,
          status,
          exitCode: code,
        });

        resolve();
      });

      child.on('error', async (err) => {
        await logStream.close();
        this.activeRuns.delete(run.id);
        
        // Update DB with failure
        this.db.prepare(`
          UPDATE task_runs 
          SET ended_at = ?, status = ?, error_message = ?
          WHERE id = ?
        `).run(Date.now(), 'failed', err.message, run.id);

        reject(err);
      });
    });
  }

  async cancelRun(runId: string): Promise<void> {
    const child = this.activeRuns.get(runId);
    if (child) {
      child.kill('SIGTERM');
      
      // Update DB
      this.db.prepare(`
        UPDATE task_runs 
        SET ended_at = ?, status = ?
        WHERE id = ?
      `).run(Date.now(), 'cancelled', runId);

      this.activeRuns.delete(runId);
    }
  }

  private isPathAllowed(filePath: string): boolean {
    const resolved = path.resolve(filePath);
    return this.config.allowedRoots.some(root => 
      resolved.startsWith(path.resolve(root))
    );
  }

  private async scanOutputFolder(folder: string): Promise<any[]> {
    try {
      const entries: any[] = [];
      
      async function scan(dir: string, basePath: string = '') {
        const items = await fs.readdir(dir, { withFileTypes: true });
        
        for (const item of items) {
          const fullPath = path.join(dir, item.name);
          const relativePath = path.join(basePath, item.name);
          
          if (item.isDirectory()) {
            if (['node_modules', '.git', '__pycache__', '.venv', 'logs'].includes(item.name)) {
              continue;
            }
            await scan(fullPath, relativePath);
          } else {
            const stats = await fs.stat(fullPath);
            entries.push({
              path: relativePath,
              name: item.name,
              type: path.extname(item.name).toLowerCase(),
              size: stats.size,
              modifiedAt: Math.floor(stats.mtimeMs / 1000),
            });
          }
        }
      }
      
      await scan(folder);
      return entries;
    } catch {
      return [];
    }
  }
}
