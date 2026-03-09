#!/usr/bin/env python3
"""
Auto-save conversation summaries to local memory
Run this after each important conversation
"""

import sys
sys.path.insert(0, '/Users/milfred/.openclaw/workspace')

from local_memory.memory_system import LocalMemorySystem
from datetime import datetime

def save_conversation_summary(summary: str, agent_id: str = "milfred", importance: int = 7):
    """Save a conversation summary to local memory."""
    memory = LocalMemorySystem()
    
    memory_id = memory.store_memory(
        content=f"[{datetime.now().strftime('%Y-%m-%d %H:%M')}] {summary}",
        agent_id=agent_id,
        category="decision" if "instruct" in summary.lower() else "general",
        importance=importance
    )
    
    print(f"✅ Saved conversation summary (ID: {memory_id})")
    return memory_id

if __name__ == "__main__":
    if len(sys.argv) > 1:
        summary = " ".join(sys.argv[1:])
        save_conversation_summary(summary)
    else:
        print("Usage: python3 save_conversation.py 'Alex instructed me to...'")
