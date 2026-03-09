"""
Alex Corp Local Memory System
A self-hosted, privacy-first memory system for OpenClaw agents.
Uses SQLite for storage and Ollama for local embeddings.
"""

import sqlite3
import json
import numpy as np
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional, Tuple
import requests
import hashlib

class LocalMemorySystem:
    """
    Local memory system for Alex Corp agents.
    Stores conversation memories with vector embeddings for semantic search.
    """
    
    def __init__(self, db_path: str = None, ollama_url: str = "http://localhost:11434"):
        """
        Initialize the local memory system.
        
        Args:
            db_path: Path to SQLite database (default: ~/.openclaw/memory/alex_memory.db)
            ollama_url: URL for Ollama API (default: http://localhost:11434)
        """
        if db_path is None:
            memory_dir = Path.home() / ".openclaw" / "memory"
            memory_dir.mkdir(parents=True, exist_ok=True)
            db_path = memory_dir / "alex_memory.db"
        
        self.db_path = db_path
        self.ollama_url = ollama_url
        self.embedding_model = "llama3.1:8b"  # Using your existing model
        self.conn = None
        
        self._init_database()
    
    def _init_database(self):
        """Initialize SQLite database with schema."""
        self.conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.conn.row_factory = sqlite3.Row
        
        # Read and execute schema
        schema_path = Path(__file__).parent / "schema.sql"
        if schema_path.exists():
            with open(schema_path, 'r') as f:
                self.conn.executescript(f.read())
        
        self.conn.commit()
    
    def _get_embedding(self, text: str) -> Optional[List[float]]:
        """
        Get embedding vector from Ollama.
        
        Args:
            text: Text to embed
            
        Returns:
            List of floats (embedding vector) or None if failed
        """
        try:
            response = requests.post(
                f"{self.ollama_url}/api/embeddings",
                json={
                    "model": self.embedding_model,
                    "prompt": text[:8192]  # Truncate if too long
                },
                timeout=30
            )
            response.raise_for_status()
            result = response.json()
            return result.get("embedding")
        except Exception as e:
            print(f"[LocalMemory] Embedding failed: {e}")
            return None
    
    def _cosine_similarity(self, a: List[float], b: List[float]) -> float:
        """Calculate cosine similarity between two vectors."""
        a = np.array(a)
        b = np.array(b)
        return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))
    
    def store_memory(
        self,
        content: str,
        agent_id: str,
        session_key: Optional[str] = None,
        importance: int = 5,
        category: str = "general",
        metadata: Optional[Dict] = None
    ) -> Optional[int]:
        """
        Store a memory with embedding.
        
        Args:
            content: The memory content
            agent_id: Which agent this memory belongs to
            session_key: Optional session identifier
            importance: Importance score 1-10
            category: Memory category (general, task, decision, fact, preference)
            metadata: Additional JSON metadata
            
        Returns:
            Memory ID if stored successfully, None otherwise
        """
        # Get embedding
        embedding = self._get_embedding(content)
        embedding_json = json.dumps(embedding) if embedding else None
        
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO memories (content, embedding, agent_id, session_key, importance, category, metadata)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            content,
            embedding_json,
            agent_id,
            session_key,
            importance,
            category,
            json.dumps(metadata) if metadata else None
        ))
        
        self.conn.commit()
        memory_id = cursor.lastrowid
        
        print(f"[LocalMemory] Stored memory {memory_id} for {agent_id}: {content[:50]}...")
        return memory_id
    
    def recall_memories(
        self,
        query: str,
        agent_id: Optional[str] = None,
        limit: int = 5,
        min_similarity: float = 0.7
    ) -> List[Dict]:
        """
        Search for relevant memories using semantic similarity.
        
        Args:
            query: Search query
            agent_id: Filter by agent (None = all agents)
            limit: Maximum number of results
            min_similarity: Minimum similarity threshold (0-1)
            
        Returns:
            List of memories with similarity scores
        """
        # Get query embedding
        query_embedding = self._get_embedding(query)
        if not query_embedding:
            # Fallback to FTS if embeddings fail
            return self._fts_search(query, agent_id, limit)
        
        # Get all memories with embeddings
        cursor = self.conn.cursor()
        if agent_id:
            cursor.execute("""
                SELECT id, content, embedding, agent_id, timestamp, importance, category
                FROM memories
                WHERE agent_id = ? AND embedding IS NOT NULL
                ORDER BY timestamp DESC
                LIMIT 100
            """, (agent_id,))
        else:
            cursor.execute("""
                SELECT id, content, embedding, agent_id, timestamp, importance, category
                FROM memories
                WHERE embedding IS NOT NULL
                ORDER BY timestamp DESC
                LIMIT 100
            """)
        
        memories = cursor.fetchall()
        
        # Calculate similarity scores
        scored_memories = []
        for mem in memories:
            mem_embedding = json.loads(mem["embedding"])
            similarity = self._cosine_similarity(query_embedding, mem_embedding)
            
            if similarity >= min_similarity:
                scored_memories.append({
                    "id": mem["id"],
                    "content": mem["content"],
                    "agent_id": mem["agent_id"],
                    "timestamp": mem["timestamp"],
                    "importance": mem["importance"],
                    "category": mem["category"],
                    "similarity": round(similarity, 3)
                })
        
        # Sort by similarity and return top results
        scored_memories.sort(key=lambda x: x["similarity"], reverse=True)
        
        # Log access
        for mem in scored_memories[:limit]:
            self._log_access(mem["id"], "recall", query)
        
        return scored_memories[:limit]
    
    def _fts_search(self, query: str, agent_id: Optional[str], limit: int) -> List[Dict]:
        """Fallback full-text search if embeddings fail."""
        cursor = self.conn.cursor()
        
        if agent_id:
            cursor.execute("""
                SELECT m.id, m.content, m.agent_id, m.timestamp, m.importance, m.category
                FROM memories m
                JOIN memories_fts fts ON m.id = fts.rowid
                WHERE memories_fts MATCH ? AND m.agent_id = ?
                ORDER BY rank
                LIMIT ?
            """, (query, agent_id, limit))
        else:
            cursor.execute("""
                SELECT m.id, m.content, m.agent_id, m.timestamp, m.importance, m.category
                FROM memories m
                JOIN memories_fts fts ON m.id = fts.rowid
                WHERE memories_fts MATCH ?
                ORDER BY rank
                LIMIT ?
            """, (query, limit))
        
        results = []
        for row in cursor.fetchall():
            results.append({
                "id": row["id"],
                "content": row["content"],
                "agent_id": row["agent_id"],
                "timestamp": row["timestamp"],
                "importance": row["importance"],
                "category": row["category"],
                "similarity": None,  # FTS doesn't give similarity
                "source": "fts"
            })
        
        return results
    
    def get_user_profile(self) -> Dict[str, List[str]]:
        """
        Get aggregated user profile facts.
        
        Returns:
            Dict with categories of facts
        """
        cursor = self.conn.cursor()
        cursor.execute("""
            SELECT category, fact FROM user_profile
            ORDER BY confidence DESC, timestamp DESC
        """)
        
        profile = {
            "preferences": [],
            "facts": [],
            "goals": [],
            "constraints": []
        }
        
        for row in cursor.fetchall():
            category = row["category"]
            if category in profile:
                profile[category].append(row["fact"])
        
        return profile
    
    def add_user_fact(self, fact: str, category: str = "preference", confidence: int = 8, source: str = None):
        """Add a fact to the user profile."""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO user_profile (fact, category, confidence, source)
            VALUES (?, ?, ?, ?)
        """, (fact, category, confidence, source))
        self.conn.commit()
        print(f"[LocalMemory] Added user fact: {fact[:50]}...")
    
    def get_recent_context(self, agent_id: str, hours: int = 24) -> List[Dict]:
        """Get recent conversation context for an agent."""
        cursor = self.conn.cursor()
        since = datetime.now() - timedelta(hours=hours)
        
        cursor.execute("""
            SELECT id, content, timestamp, category
            FROM memories
            WHERE agent_id = ? AND timestamp > ?
            ORDER BY timestamp DESC
            LIMIT 20
        """, (agent_id, since.isoformat()))
        
        return [dict(row) for row in cursor.fetchall()]
    
    def delete_memory(self, memory_id: int):
        """Delete a specific memory."""
        cursor = self.conn.cursor()
        cursor.execute("DELETE FROM memories WHERE id = ?", (memory_id,))
        self.conn.commit()
        print(f"[LocalMemory] Deleted memory {memory_id}")
    
    def get_memory_stats(self) -> Dict:
        """Get statistics about the memory system."""
        cursor = self.conn.cursor()
        
        stats = {}
        
        # Total memories
        cursor.execute("SELECT COUNT(*) FROM memories")
        stats["total_memories"] = cursor.fetchone()[0]
        
        # By agent
        cursor.execute("SELECT agent_id, COUNT(*) FROM memories GROUP BY agent_id")
        stats["by_agent"] = {row[0]: row[1] for row in cursor.fetchall()}
        
        # By category
        cursor.execute("SELECT category, COUNT(*) FROM memories GROUP BY category")
        stats["by_category"] = {row[0]: row[1] for row in cursor.fetchall()}
        
        # User profile facts
        cursor.execute("SELECT COUNT(*) FROM user_profile")
        stats["user_facts"] = cursor.fetchone()[0]
        
        # Database size
        db_size = Path(self.db_path).stat().st_size
        stats["db_size_mb"] = round(db_size / (1024 * 1024), 2)
        
        return stats
    
    def _log_access(self, memory_id: int, access_type: str, query: str = None):
        """Log memory access for analytics."""
        cursor = self.conn.cursor()
        cursor.execute("""
            INSERT INTO memory_access_log (memory_id, access_type, query)
            VALUES (?, ?, ?)
        """, (memory_id, access_type, query))
        self.conn.commit()
    
    def cleanup_old_memories(self, days: int = 90):
        """Delete memories older than specified days (except high importance)."""
        cursor = self.conn.cursor()
        cutoff = datetime.now() - timedelta(days=days)
        
        cursor.execute("""
            DELETE FROM memories
            WHERE timestamp < ? AND importance < 7
        """, (cutoff.isoformat(),))
        
        deleted = cursor.rowcount
        self.conn.commit()
        print(f"[LocalMemory] Cleaned up {deleted} old memories")
        return deleted
    
    def close(self):
        """Close database connection."""
        if self.conn:
            self.conn.close()
    
    def __enter__(self):
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.close()


# Convenience function for OpenClaw integration
def get_memory_system() -> LocalMemorySystem:
    """Get or create the singleton memory system instance."""
    return LocalMemorySystem()
