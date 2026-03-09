import { sqliteTable, text, integer } from 'drizzle-orm/sqlite-core';

// Plane project cache (synced from Plane API)
export const planeProjects = sqliteTable('plane_projects', {
  id: text('id').primaryKey(), // Plane project ID
  name: text('name').notNull(),
  identifier: text('identifier').notNull(), // URL slug
  description: text('description'),
  workspaceSlug: text('workspace_slug').notNull(),
  syncedAt: integer('synced_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

// Plane issue cache (synced from Plane API)
export const planeIssues = sqliteTable('plane_issues', {
  id: text('id').primaryKey(), // Plane issue ID
  projectId: text('project_id').notNull(),
  sequenceId: text('sequence_id').notNull(), // e.g., "PROJ-123"
  name: text('name').notNull(),
  description: text('description'),
  state: text('state').notNull(), // status
  priority: text('priority'),
  assigneeId: text('assignee_id'),
  createdAt: integer('created_at', { mode: 'timestamp' }),
  updatedAt: integer('updated_at', { mode: 'timestamp' }),
  syncedAt: integer('synced_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

// OpenClaw executions
export const executions = sqliteTable('executions', {
  id: text('id').primaryKey(),
  planeIssueId: text('plane_issue_id').notNull(),
  projectId: text('project_id').notNull(),
  agentId: text('agent_id'),
  startedAt: integer('started_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
  endedAt: integer('ended_at', { mode: 'timestamp' }),
  status: text('status', { enum: ['running', 'completed', 'failed', 'cancelled'] }).notNull().default('running'),
  exitCode: integer('exit_code'),
  logFilePath: text('log_file_path').notNull(),
  outputFiles: text('output_files'), // JSON array
  errorMessage: text('error_message'),
});

// Agent assignments
export const agentAssignments = sqliteTable('agent_assignments', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  planeIssueId: text('plane_issue_id').notNull(),
  agentId: text('agent_id').notNull(),
  assignedAt: integer('assigned_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
  notes: text('notes'),
});

// Chat sessions (per Plane issue)
export const chatSessions = sqliteTable('chat_sessions', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  planeIssueId: text('plane_issue_id').notNull(),
  agentId: text('agent_id'),
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
  updatedAt: integer('updated_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

// Chat messages
export const chatMessages = sqliteTable('chat_messages', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  sessionId: text('session_id').notNull(),
  role: text('role', { enum: ['user', 'assistant', 'system'] }).notNull(),
  content: text('content').notNull(),
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

// Scheduled jobs
export const scheduledJobs = sqliteTable('scheduled_jobs', {
  id: text('id').primaryKey().$defaultFn(() => crypto.randomUUID()),
  name: text('name').notNull(),
  planeIssueId: text('plane_issue_id').notNull(),
  projectId: text('project_id').notNull(),
  agentId: text('agent_id'),
  cronExpression: text('cron_expression').notNull(),
  enabled: integer('enabled', { mode: 'boolean' }).notNull().default(true),
  createdAt: integer('created_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});

// Settings
export const settings = sqliteTable('settings', {
  key: text('key').primaryKey(),
  value: text('value'),
  updatedAt: integer('updated_at', { mode: 'timestamp' }).$defaultFn(() => new Date()),
});
