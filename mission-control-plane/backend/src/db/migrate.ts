import Database from 'better-sqlite3';
import { drizzle } from 'drizzle-orm/better-sqlite3';
import { migrate } from 'drizzle-orm/better-sqlite3/migrator';
import path from 'path';
import os from 'os';
import fs from 'fs';

const DB_PATH = path.join(os.homedir(), '.openclaw', 'mission-control-plane.db');

// Ensure directory exists
fs.mkdirSync(path.dirname(DB_PATH), { recursive: true });

const sqlite = new Database(DB_PATH);
export const db = drizzle(sqlite);

export function runMigrations() {
  console.log('Running database migrations...');
  
  // Create tables if they don't exist
  sqlite.exec(`
    CREATE TABLE IF NOT EXISTS plane_projects (
      id TEXT PRIMARY KEY,
      name TEXT NOT NULL,
      identifier TEXT NOT NULL,
      description TEXT,
      workspace_slug TEXT NOT NULL,
      synced_at INTEGER DEFAULT (unixepoch())
    );
    
    CREATE TABLE IF NOT EXISTS plane_issues (
      id TEXT PRIMARY KEY,
      project_id TEXT NOT NULL,
      sequence_id TEXT NOT NULL,
      name TEXT NOT NULL,
      description TEXT,
      state TEXT NOT NULL,
      priority TEXT,
      assignee_id TEXT,
      created_at INTEGER,
      updated_at INTEGER,
      synced_at INTEGER DEFAULT (unixepoch())
    );
    
    CREATE TABLE IF NOT EXISTS executions (
      id TEXT PRIMARY KEY,
      plane_issue_id TEXT NOT NULL,
      project_id TEXT NOT NULL,
      agent_id TEXT,
      started_at INTEGER DEFAULT (unixepoch()),
      ended_at INTEGER,
      status TEXT DEFAULT 'running',
      exit_code INTEGER,
      log_file_path TEXT NOT NULL,
      output_files TEXT,
      error_message TEXT
    );
    
    CREATE TABLE IF NOT EXISTS agent_assignments (
      id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
      plane_issue_id TEXT NOT NULL,
      agent_id TEXT NOT NULL,
      assigned_at INTEGER DEFAULT (unixepoch()),
      notes TEXT
    );
    
    CREATE TABLE IF NOT EXISTS chat_sessions (
      id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
      plane_issue_id TEXT NOT NULL,
      agent_id TEXT,
      created_at INTEGER DEFAULT (unixepoch()),
      updated_at INTEGER DEFAULT (unixepoch())
    );
    
    CREATE TABLE IF NOT EXISTS chat_messages (
      id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
      session_id TEXT NOT NULL,
      role TEXT NOT NULL,
      content TEXT NOT NULL,
      created_at INTEGER DEFAULT (unixepoch())
    );
    
    CREATE TABLE IF NOT EXISTS scheduled_jobs (
      id TEXT PRIMARY KEY DEFAULT (lower(hex(randomblob(16)))),
      name TEXT NOT NULL,
      plane_issue_id TEXT NOT NULL,
      project_id TEXT NOT NULL,
      agent_id TEXT,
      cron_expression TEXT NOT NULL,
      enabled INTEGER DEFAULT 1,
      created_at INTEGER DEFAULT (unixepoch())
    );
    
    CREATE TABLE IF NOT EXISTS settings (
      key TEXT PRIMARY KEY,
      value TEXT,
      updated_at INTEGER DEFAULT (unixepoch())
    );
    
    CREATE INDEX IF NOT EXISTS idx_issues_project ON plane_issues(project_id);
    CREATE INDEX IF NOT EXISTS idx_issues_state ON plane_issues(state);
    CREATE INDEX IF NOT EXISTS idx_executions_issue ON executions(plane_issue_id);
    CREATE INDEX IF NOT EXISTS idx_messages_session ON chat_messages(session_id);
  `);
  
  console.log('Migrations complete');
}
