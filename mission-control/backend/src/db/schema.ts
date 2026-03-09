import { sqliteTable, text, integer } from 'drizzle-orm/sqlite-core';

export const projects = sqliteTable('projects', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  name: text('name').notNull(),
  description: text('description'),
  rootPath: text('root_path').notNull(),
  outputPath: text('output_path').notNull(),
  gitUrl: text('git_url'),
  operationsCadence: text('operations_cadence'),
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
  updatedAt: integer('updated_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

export const tasks = sqliteTable('tasks', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  projectId: text('project_id').notNull().references(() => projects.id, { onDelete: 'cascade' }),
  title: text('title').notNull(),
  description: text('description'),
  type: text('type', { enum: ['plan', 'build', 'ops'] }).notNull(),
  priority: text('priority', { enum: ['low', 'medium', 'high', 'urgent'] }).notNull().default('medium'),
  status: text('status', { enum: ['backlog', 'planned', 'in-progress', 'blocked', 'done'] }).notNull().default('backlog'),
  dueDate: integer('due_date', { mode: 'timestamp' }),
  assigneeAgentId: text('assignee_agent_id'),
  outputFolder: text('output_folder'),
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
  updatedAt: integer('updated_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

export const taskDeliverables = sqliteTable('task_deliverables', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  taskId: text('task_id').notNull().references(() => tasks.id, { onDelete: 'cascade' }),
  description: text('description').notNull(),
  completed: integer('completed', { mode: 'boolean' }).notNull().default(false),
});

export const taskLinks = sqliteTable('task_links', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  taskId: text('task_id').notNull().references(() => tasks.id, { onDelete: 'cascade' }),
  title: text('title'),
  url: text('url').notNull(),
});

export const taskRuns = sqliteTable('task_runs', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  taskId: text('task_id').notNull().references(() => tasks.id, { onDelete: 'cascade' }),
  startedAt: integer('started_at', { mode: 'timestamp' }),
  endedAt: integer('ended_at', { mode: 'timestamp' }),
  exitCode: integer('exit_code'),
  status: text('status', { enum: ['running', 'completed', 'failed', 'cancelled'] }).notNull().default('running'),
  logFilePath: text('log_file_path'),
  baselineFiles: text('baseline_files'), // JSON
  producedFiles: text('produced_files'), // JSON
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

export const agents = sqliteTable('agents', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  name: text('name').notNull(),
  openclawAgentId: text('openclaw_agent_id').unique(),
  notes: text('notes'),
  capabilities: text('capabilities'), // JSON array
  status: text('status').notNull().default('available'),
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

export const projectAgents = sqliteTable('project_agents', {
  projectId: text('project_id').notNull().references(() => projects.id, { onDelete: 'cascade' }),
  agentId: text('agent_id').notNull().references(() => agents.id, { onDelete: 'cascade' }),
  isPrimary: integer('is_primary', { mode: 'boolean' }).notNull().default(false),
  roleDescription: text('role_description'),
}, (table) => ({
  pk: { columns: [table.projectId, table.agentId] },
}));

export const schedulerJobs = sqliteTable('scheduler_jobs', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  name: text('name').notNull(),
  projectId: text('project_id').notNull().references(() => projects.id, { onDelete: 'cascade' }),
  jobType: text('job_type', { enum: ['run_task', 'agent_prompt', 'maintenance_script'] }).notNull(),
  taskId: text('task_id').references(() => tasks.id),
  agentId: text('agent_id').references(() => agents.id),
  prompt: text('prompt'),
  scriptPath: text('script_path'),
  cronExpression: text('cron_expression').notNull(),
  timezone: text('timezone').notNull().default('UTC'),
  enabled: integer('enabled', { mode: 'boolean' }).notNull().default(true),
  allowOverlap: integer('allow_overlap', { mode: 'boolean' }).notNull().default(false),
  timeoutSeconds: integer('timeout_seconds').notNull().default(1800),
  maxRetries: integer('max_retries').notNull().default(3),
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
  updatedAt: integer('updated_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

export const schedulerLogs = sqliteTable('scheduler_logs', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  jobId: text('job_id').notNull().references(() => schedulerJobs.id, { onDelete: 'cascade' }),
  startedAt: integer('started_at', { mode: 'timestamp' }),
  endedAt: integer('ended_at', { mode: 'timestamp' }),
  status: text('status', { enum: ['running', 'completed', 'failed', 'cancelled', 'skipped'] }).notNull(),
  exitCode: integer('exit_code'),
  output: text('output'),
  errorMessage: text('error_message'),
  retryCount: integer('retry_count').notNull().default(0),
});

export const chatSessions = sqliteTable('chat_sessions', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  projectId: text('project_id').notNull().references(() => projects.id, { onDelete: 'cascade' }),
  agentId: text('agent_id').references(() => agents.id),
  taskId: text('task_id').references(() => tasks.id),
  title: text('title'),
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
  updatedAt: integer('updated_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

export const chatMessages = sqliteTable('chat_messages', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  sessionId: text('session_id').notNull().references(() => chatSessions.id, { onDelete: 'cascade' }),
  role: text('role', { enum: ['user', 'assistant', 'system'] }).notNull(),
  content: text('content').notNull(),
  attachedFiles: text('attached_files'), // JSON array
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

export const fileIndex = sqliteTable('file_index', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  projectId: text('project_id').notNull().references(() => projects.id, { onDelete: 'cascade' }),
  filePath: text('file_path').notNull(),
  fileName: text('file_name'),
  fileType: text('file_type'),
  fileSize: integer('file_size'),
  modifiedAt: integer('modified_at', { mode: 'timestamp' }),
  indexedAt: integer('indexed_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
}, (table) => ({
  uniquePath: { columns: [table.projectId, table.filePath] },
}));

export const settings = sqliteTable('settings', {
  key: text('key').primaryKey(),
  value: text('value'),
  updatedAt: integer('updated_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});
