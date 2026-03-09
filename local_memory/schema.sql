-- Alex Corp Local Memory System Schema
-- Stores conversation memories with vector embeddings for semantic search

-- Main memories table
CREATE TABLE IF NOT EXISTS memories (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    content TEXT NOT NULL,
    embedding BLOB, -- JSON array of floats
    agent_id TEXT NOT NULL, -- Which agent this memory belongs to
    session_key TEXT, -- OpenClaw session key
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    importance INTEGER DEFAULT 5, -- 1-10 scale
    category TEXT DEFAULT 'general', -- general, task, decision, fact, preference
    metadata JSON -- Additional JSON metadata
);

-- User profile facts (static memories about the user)
CREATE TABLE IF NOT EXISTS user_profile (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fact TEXT NOT NULL,
    category TEXT DEFAULT 'preference', -- preference, fact, goal, constraint
    source TEXT, -- Where did we learn this
    confidence INTEGER DEFAULT 8, -- 1-10 scale
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    last_accessed DATETIME
);

-- Agent-specific context (dynamic facts about recent interactions)
CREATE TABLE IF NOT EXISTS agent_context (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    agent_id TEXT NOT NULL,
    context_type TEXT DEFAULT 'recent', -- recent, recurring, critical
    content TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    expires_at DATETIME -- When this context should be forgotten
);

-- Conversation summaries (for long-term recall)
CREATE TABLE IF NOT EXISTS conversation_summaries (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    session_key TEXT NOT NULL,
    summary TEXT NOT NULL,
    key_points JSON, -- Array of important points
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Memory access log (for analytics and LRU cache)
CREATE TABLE IF NOT EXISTS memory_access_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    memory_id INTEGER,
    access_type TEXT, -- recall, store, search
    query TEXT, -- What was being searched for
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (memory_id) REFERENCES memories(id)
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_memories_agent ON memories(agent_id);
CREATE INDEX IF NOT EXISTS idx_memories_timestamp ON memories(timestamp);
CREATE INDEX IF NOT EXISTS idx_memories_category ON memories(category);
CREATE INDEX IF NOT EXISTS idx_agent_context_agent ON agent_context(agent_id);
CREATE INDEX IF NOT EXISTS idx_agent_context_expires ON agent_context(expires_at);

-- Full-text search index
CREATE VIRTUAL TABLE IF NOT EXISTS memories_fts USING fts5(
    content,
    agent_id,
    category,
    content='memories',
    content_rowid='id'
);

-- Triggers to keep FTS index in sync
CREATE TRIGGER IF NOT EXISTS memories_ai AFTER INSERT ON memories BEGIN
    INSERT INTO memories_fts(rowid, content, agent_id, category)
    VALUES (new.id, new.content, new.agent_id, new.category);
END;

CREATE TRIGGER IF NOT EXISTS memories_ad AFTER DELETE ON memories BEGIN
    INSERT INTO memories_fts(memories_fts, rowid, content, agent_id, category)
    VALUES ('delete', old.id, old.content, old.agent_id, old.category);
END;

CREATE TRIGGER IF NOT EXISTS memories_au AFTER UPDATE ON memories BEGIN
    INSERT INTO memories_fts(memories_fts, rowid, content, agent_id, category)
    VALUES ('delete', old.id, old.content, old.agent_id, old.category);
    INSERT INTO memories_fts(rowid, content, agent_id, category)
    VALUES (new.id, new.content, new.agent_id, new.category);
END;
