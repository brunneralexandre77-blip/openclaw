import { spawn, ChildProcess } from 'child_process';
import { Server } from 'socket.io';
import path from 'path';
import fs from 'fs/promises';
import { drizzle } from 'drizzle-orm/better-sqlite3';
import Database from 'better-sqlite3';

interface TaskExecution {
  id: string;
  planeIssueId: string;
  projectId: string;
  status: 'running' | 'completed' | 'failed' | 'cancelled';
  startedAt: number;
  endedAt?: number;
  exitCode?: number;
  logFilePath: string;
  outputFiles: string[];
}

interface RunnerConfig {
  cliPath: string;
  allowedRoots: string[];
  defaultOutputPath: string;
}

export class OpenClawRunner {
  private activeRuns: Map<string, ChildProcess> = new Map();
  private db: ReturnType<typeof drizzle>;

  constructor(
    private config: RunnerConfig,
    private io: Server
  ) {
    const DB_PATH = path.join(process.env.HOME || '/tmp', '.openclaw', 'mission-control-plane.db');
    const sqlite = new Database(DB_PATH);
    this.db = drizzle(sqlite);
  }

  async executePlaneIssue(
    planeIssueId: string,
    projectId: string,
    issueTitle: string,
    options: { agentId?: string; timeout?: number } = {}
  ): Promise<TaskExecution> {
    const executionId = crypto.randomUUID();
    const outputFolder = path.join(this.config.defaultOutputPath, projectId, executionId);
    const logFilePath = path.join(outputFolder, 'execution.log');

    // Ensure directories exist
    await fs.mkdir(outputFolder, { recursive: true });

    const execution: TaskExecution = {
      id: executionId,
      planeIssueId,
      projectId,
      status: 'running',
      startedAt: Date.now(),
      logFilePath,
      outputFiles: [],
    };

    // Save to database
    this.db.prepare(`
      INSERT INTO executions (id, plane_issue_id, project_id, started_at, status, log_file_path)
      VALUES (?, ?, ?, ?, ?, ?)
    `).run(
      executionId,
      planeIssueId,
      projectId,
      execution.startedAt,
      'running',
      logFilePath
    );

    // Start execution
    this.runProcess(execution, issueTitle, options);

    return execution;
  }

  private async runProcess(
    execution: TaskExecution,
    issueTitle: string,
    options: { agentId?: string; timeout?: number }
  ) {
    const outputFolder = path.dirname(execution.logFilePath);
    
    // Build command
    const args = [
      'run',
      '--task', execution.planeIssueId,
      '--output', outputFolder,
      '--prompt', issueTitle,
    ];

    if (options.agentId) {
      args.push('--agent', options.agentId);
    }

    // Check if running in stub mode
    const isStubMode = process.env.OPENCLAW_STUB === 'true';

    if (isStubMode) {
      await this.runStubMode(execution, outputFolder);
    } else {
      await this.runRealMode(execution, args, outputFolder, options.timeout);
    }
  }

  private async runStubMode(execution: TaskExecution, outputFolder: string) {
    const logs = [
      `[${new Date().toISOString()}] Starting execution: ${execution.id}`,
      `[${new Date().toISOString()}] Task: ${execution.planeIssueId}`,
      `[${new Date().toISOString()}] Output: ${outputFolder}`,
      `[${new Date().toISOString()}] Executing OpenClaw agent...`,
      `[${new Date().toISOString()}] Processing...`,
      `[${new Date().toISOString()}] Generating artifacts...`,
      `[${new Date().toISOString()}] Execution completed successfully`,
    ];

    // Write logs gradually
    for (let i = 0; i < logs.length; i++) {
      await new Promise(r => setTimeout(r, 500));
      await fs.appendFile(execution.logFilePath, logs[i] + '\n');
      
      this.io.to(`execution:${execution.id}`).emit('execution_log', {
        executionId: execution.id,
        data: logs[i],
        isError: false,
      });
    }

    // Create output file
    const outputFile = path.join(outputFolder, `result-${Date.now()}.txt`);
    await fs.writeFile(outputFile, `Execution result for ${execution.planeIssueId}`);

    // Update execution
    execution.status = 'completed';
    execution.endedAt = Date.now();
    execution.exitCode = 0;
    execution.outputFiles = [outputFile];

    this.db.prepare(`
      UPDATE executions 
      SET ended_at = ?, exit_code = ?, status = ?, output_files = ?
      WHERE id = ?
    `).run(
      execution.endedAt,
      0,
      'completed',
      JSON.stringify([outputFile]),
      execution.id
    );

    this.io.to(`execution:${execution.id}`).emit('execution_status', {
      executionId: execution.id,
      status: 'completed',
      exitCode: 0,
    });
  }

  private async runRealMode(
    execution: TaskExecution,
    args: string[],
    outputFolder: string,
    timeout: number = 300000
  ) {
    return new Promise(async (resolve, reject) => {
      const child = spawn(this.config.cliPath, args, {
        cwd: outputFolder,
        env: {
          ...process.env,
          OPENCLAW_EXECUTION: execution.id,
          OPENCLAW_PLANE_ISSUE: execution.planeIssueId,
        },
        timeout,
      });

      this.activeRuns.set(execution.id, child);

      const logStream = await fs.open(execution.logFilePath, 'a');

      child.stdout.on('data', async (data) => {
        const line = data.toString();
        await logStream.write(line);
        this.io.to(`execution:${execution.id}`).emit('execution_log', {
          executionId: execution.id,
          data: line,
          isError: false,
        });
      });

      child.stderr.on('data', async (data) => {
        const line = data.toString();
        await logStream.write(line);
        this.io.to(`execution:${execution.id}`).emit('execution_log', {
          executionId: execution.id,
          data: line,
          isError: true,
        });
      });

      child.on('close', async (code) => {
        await logStream.close();
        this.activeRuns.delete(execution.id);

        const status = code === 0 ? 'completed' : 'failed';
        const endedAt = Date.now();

        this.db.prepare(`
          UPDATE executions 
          SET ended_at = ?, exit_code = ?, status = ?
          WHERE id = ?
        `).run(endedAt, code, status, execution.id);

        this.io.to(`execution:${execution.id}`).emit('execution_status', {
          executionId: execution.id,
          status,
          exitCode: code,
        });

        resolve(undefined);
      });

      child.on('error', async (err) => {
        await logStream.close();
        this.activeRuns.delete(execution.id);

        this.db.prepare(`
          UPDATE executions 
          SET ended_at = ?, status = ?, error_message = ?
          WHERE id = ?
        `).run(Date.now(), 'failed', err.message, execution.id);

        reject(err);
      });
    });
  }

  async cancelExecution(executionId: string) {
    const child = this.activeRuns.get(executionId);
    if (child) {
      child.kill('SIGTERM');
      
      this.db.prepare(`
        UPDATE executions SET ended_at = ?, status = ? WHERE id = ?
      `).run(Date.now(), 'cancelled', executionId);
    }
  }

  getExecutionHistory(planeIssueId: string) {
    return this.db.prepare(`
      SELECT * FROM executions WHERE plane_issue_id = ? ORDER BY started_at DESC
    `).all(planeIssueId);
  }
}
