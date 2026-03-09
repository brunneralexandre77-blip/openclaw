"""
OpenClaw Integration for Alex Corp Local Memory System
This module provides hooks for OpenClaw agents to use local memory.
"""

import os
import sys
from pathlib import Path
from typing import Optional, List, Dict

# Add local_memory to path
sys.path.insert(0, str(Path(__file__).parent))

from memory_system import LocalMemorySystem


class OpenClawMemoryHook:
    """
    Integration hook for OpenClaw agents.
    Provides auto-recall and auto-capture functionality similar to Supermemory.
    """
    
    def __init__(self, agent_id: str):
        """
        Initialize memory hook for an agent.
        
        Args:
            agent_id: Unique identifier for the agent (e.g., 'milfred', 'trading_bot')
        """
        self.agent_id = agent_id
        self.memory = LocalMemorySystem()
        self.recall_enabled = True
        self.capture_enabled = True
        self.max_recall_results = 5
    
    def before_turn(self, user_message: str, conversation_history: List[Dict] = None) -> Optional[str]:
        """
        Called before each AI turn to inject relevant context.
        
        Args:
            user_message: The user's input message
            conversation_history: Previous messages in conversation
            
        Returns:
            Context string to prepend to the prompt, or None if no relevant memories
        """
        if not self.recall_enabled:
            return None
        
        # Search for relevant memories
        memories = self.memory.recall_memories(
            query=user_message,
            agent_id=self.agent_id,
            limit=self.max_recall_results,
            min_similarity=0.65  # Slightly lower threshold for better recall
        )
        
        if not memories:
            return None
        
        # Format memories as context
        context_parts = []
        
        # Add user profile if this is first turn
        if not conversation_history or len(conversation_history) < 2:
            profile = self.memory.get_user_profile()
            if profile["preferences"] or profile["facts"]:
                context_parts.append("## User Profile")
                for fact in profile["preferences"][:3]:
                    context_parts.append(f"- Preference: {fact}")
                for fact in profile["facts"][:3]:
                    context_parts.append(f"- Fact: {fact}")
                context_parts.append("")
        
        # Add relevant memories
        context_parts.append("## Relevant Context from Previous Conversations")
        for mem in memories:
            sim_indicator = "🔴" if mem.get('similarity', 0) > 0.85 else "🟡" if mem.get('similarity', 0) > 0.75 else "⚪"
            context_parts.append(f"{sim_indicator} {mem['content']}")
        
        context_parts.append("\nUse the above context naturally when relevant, but focus on the current conversation.")
        
        return "\n".join(context_parts)
    
    def after_turn(self, user_message: str, assistant_response: str, importance: int = 5):
        """
        Called after each AI turn to capture important information.
        
        Args:
            user_message: What the user said
            assistant_response: What the AI responded
            importance: How important this exchange was (1-10)
        """
        if not self.capture_enabled:
            return
        
        # Only capture if it seems important
        if importance < 4:
            return
        
        # Store user message
        if len(user_message) > 10:  # Skip very short messages
            self.memory.store_memory(
                content=f"User said: {user_message}",
                agent_id=self.agent_id,
                category="general",
                importance=importance
            )
        
        # Store key decisions or facts from assistant response
        if len(assistant_response) > 20:
            # Extract key sentences (simplified)
            sentences = assistant_response.split('.')
            for sentence in sentences[:2]:  # Store first 2 sentences
                if len(sentence.strip()) > 30:
                    self.memory.store_memory(
                        content=f"Previous response: {sentence.strip()}",
                        agent_id=self.agent_id,
                        category="general",
                        importance=importance
                    )
    
    def store_decision(self, decision: str, context: str = ""):
        """
        Store an important decision made by the agent.
        
        Args:
            decision: The decision that was made
            context: Additional context about the decision
        """
        content = f"Decision: {decision}"
        if context:
            content += f" | Context: {context}"
        
        self.memory.store_memory(
            content=content,
            agent_id=self.agent_id,
            category="decision",
            importance=8  # Decisions are important
        )
    
    def store_user_preference(self, preference: str, confidence: int = 8):
        """
        Store a user preference discovered during conversation.
        
        Args:
            preference: The preference to store
            confidence: How confident we are (1-10)
        """
        # Add to user profile
        self.memory.add_user_fact(
            fact=preference,
            category="preference",
            confidence=confidence,
            source=f"{self.agent_id} conversation"
        )
        
        # Also store as memory
        self.memory.store_memory(
            content=f"User preference: {preference}",
            agent_id=self.agent_id,
            category="preference",
            importance=9
        )
    
    def get_recent_context(self, hours: int = 24) -> str:
        """
        Get recent conversation context as formatted string.
        
        Args:
            hours: How many hours back to look
            
        Returns:
            Formatted context string
        """
        memories = self.memory.get_recent_context(self.agent_id, hours)
        
        if not memories:
            return ""
        
        lines = ["## Recent Activity"]
        for mem in memories[:10]:  # Limit to 10 recent items
            lines.append(f"- {mem['content'][:100]}")
        
        return "\n".join(lines)
    
    def search(self, query: str, limit: int = 5) -> List[Dict]:
        """
        Search memories manually.
        
        Args:
            query: Search query
            limit: Max results
            
        Returns:
            List of matching memories
        """
        return self.memory.recall_memories(
            query=query,
            agent_id=self.agent_id,
            limit=limit
        )
    
    def close(self):
        """Clean up resources."""
        self.memory.close()


# Factory function for easy agent initialization
def create_memory_hook(agent_id: str) -> OpenClawMemoryHook:
    """
    Create a memory hook for an OpenClaw agent.
    
    Usage in an OpenClaw agent:
    
        from local_memory.openclaw_integration import create_memory_hook
        
        class MyAgent:
            def __init__(self):
                self.memory = create_memory_hook("my_agent_id")
            
            def process_message(self, user_input):
                # Before calling AI
                context = self.memory.before_turn(user_input)
                
                # Call AI with context
                response = ai.generate(user_input, context=context)
                
                # After AI responds
                self.memory.after_turn(user_input, response)
                
                return response
    """
    return OpenClawMemoryHook(agent_id)


# Convenience functions for direct use
def recall_for_agent(agent_id: str, query: str, limit: int = 5) -> str:
    """
    Quick recall function for use in agent prompts.
    
    Returns formatted context string ready to inject.
    """
    hook = create_memory_hook(agent_id)
    context = hook.before_turn(query)
    hook.close()
    return context or ""


def store_for_agent(agent_id: str, content: str, category: str = "general", importance: int = 5):
    """
    Quick store function.
    """
    memory = LocalMemorySystem()
    memory.store_memory(
        content=content,
        agent_id=agent_id,
        category=category,
        importance=importance
    )
    memory.close()
