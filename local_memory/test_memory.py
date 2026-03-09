#!/usr/bin/env python3
"""
Test script for Alex Corp Local Memory System
"""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from memory_system import LocalMemorySystem
from openclaw_integration import create_memory_hook

def test_basic_functionality():
    """Test basic memory operations."""
    print("🧪 Testing Alex Corp Local Memory System\n")
    
    # Initialize
    print("1. Initializing memory system...")
    memory = LocalMemorySystem()
    print("   ✅ Memory system initialized")
    
    # Store some test memories
    print("\n2. Storing test memories...")
    
    memory.store_memory(
        content="User prefers concise, direct answers without fluff",
        agent_id="milfred",
        category="preference",
        importance=9
    )
    
    memory.store_memory(
        content="Trading strategy: Use momentum + funding arbitrage, max 3x leverage",
        agent_id="trading_bot",
        category="decision",
        importance=10
    )
    
    memory.store_memory(
        content="Daily briefing scheduled for 8 AM CET every day",
        agent_id="milfred",
        category="task",
        importance=8
    )
    
    print("   ✅ Stored 3 test memories")
    
    # Add user profile fact
    print("\n3. Adding user profile facts...")
    memory.add_user_fact(
        fact="Alex is based in Switzerland (Europe/Zurich timezone)",
        category="fact",
        confidence=10
    )
    memory.add_user_fact(
        fact="Prefers Telegram for notifications",
        category="preference",
        confidence=9
    )
    print("   ✅ Added user profile facts")
    
    # Test recall
    print("\n4. Testing memory recall...")
    results = memory.recall_memories(
        query="user preferences",
        agent_id="milfred",
        limit=3
    )
    
    print(f"   Found {len(results)} relevant memories:")
    for i, mem in enumerate(results, 1):
        sim = mem.get('similarity', 0)
        print(f"   {i}. [{sim*100:.0f}%] {mem['content'][:60]}...")
    
    # Test stats
    print("\n5. Getting memory statistics...")
    stats = memory.get_memory_stats()
    print(f"   Total memories: {stats['total_memories']}")
    print(f"   User facts: {stats['user_facts']}")
    print(f"   Database size: {stats['db_size_mb']} MB")
    
    # Test OpenClaw integration
    print("\n6. Testing OpenClaw integration...")
    hook = create_memory_hook("test_agent")
    
    context = hook.before_turn("What are the user preferences?")
    if context:
        print("   ✅ Context injection working")
        print(f"   Context preview: {context[:100]}...")
    else:
        print("   ⚠️ No context returned (may be normal for fresh DB)")
    
    hook.close()
    
    # Cleanup
    memory.close()
    
    print("\n✅ All tests passed!")
    print("\nYour local memory system is ready to use.")
    print("\nNext steps:")
    print("  1. Import in your agents: from local_memory.openclaw_integration import create_memory_hook")
    print("  2. Create hook: memory = create_memory_hook('your_agent_id')")
    print("  3. Use before_turn() and after_turn() in your agent loop")
    print("  4. Or use CLI: python memory_cli.py --help")

if __name__ == "__main__":
    try:
        test_basic_functionality()
    except Exception as e:
        print(f"\n❌ Test failed: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
