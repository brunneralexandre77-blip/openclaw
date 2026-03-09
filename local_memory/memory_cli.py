#!/usr/bin/env python3
"""
Alex Corp Memory CLI
Command-line interface for managing local memories.
"""

import sys
import argparse
import json
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from memory_system import LocalMemorySystem


def main():
    parser = argparse.ArgumentParser(
        description="Alex Corp Local Memory System CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Store a memory
  python memory_cli.py store "User prefers concise answers" --agent milfred --importance 8

  # Recall memories
  python memory_cli.py recall "user preferences" --agent milfred --limit 5

  # View stats
  python memory_cli.py stats

  # List recent memories
  python memory_cli.py list --agent trading_bot --limit 10
        """
    )
    
    subparsers = parser.add_subparsers(dest="command", help="Command to run")
    
    # Store command
    store_parser = subparsers.add_parser("store", help="Store a memory")
    store_parser.add_argument("content", help="Memory content to store")
    store_parser.add_argument("--agent", "-a", required=True, help="Agent ID")
    store_parser.add_argument("--category", "-c", default="general", 
                             choices=["general", "task", "decision", "fact", "preference"],
                             help="Memory category")
    store_parser.add_argument("--importance", "-i", type=int, default=5,
                             help="Importance 1-10 (default: 5)")
    store_parser.add_argument("--session", "-s", help="Session key")
    
    # Recall command
    recall_parser = subparsers.add_parser("recall", help="Recall memories")
    recall_parser.add_argument("query", help="Search query")
    recall_parser.add_argument("--agent", "-a", help="Filter by agent")
    recall_parser.add_argument("--limit", "-l", type=int, default=5, help="Max results")
    recall_parser.add_argument("--min-similarity", "-t", type=float, default=0.7,
                              help="Minimum similarity 0-1 (default: 0.7)")
    
    # List command
    list_parser = subparsers.add_parser("list", help="List memories")
    list_parser.add_argument("--agent", "-a", help="Filter by agent")
    list_parser.add_argument("--limit", "-l", type=int, default=20, help="Max results")
    list_parser.add_argument("--category", "-c", help="Filter by category")
    
    # Stats command
    subparsers.add_parser("stats", help="Show memory statistics")
    
    # Profile commands
    profile_parser = subparsers.add_parser("profile", help="User profile management")
    profile_subparsers = profile_parser.add_subparsers(dest="profile_command")
    
    profile_add = profile_subparsers.add_parser("add", help="Add user fact")
    profile_add.add_argument("fact", help="Fact to add")
    profile_add.add_argument("--category", "-c", default="preference",
                            choices=["preference", "fact", "goal", "constraint"])
    profile_add.add_argument("--confidence", type=int, default=8, help="Confidence 1-10")
    
    profile_subparsers.add_parser("show", help="Show user profile")
    
    # Cleanup command
    cleanup_parser = subparsers.add_parser("cleanup", help="Clean old memories")
    cleanup_parser.add_argument("--days", "-d", type=int, default=90,
                               help="Delete memories older than N days (default: 90)")
    
    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a memory")
    delete_parser.add_argument("id", type=int, help="Memory ID to delete")
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    memory = LocalMemorySystem()
    
    try:
        if args.command == "store":
            memory_id = memory.store_memory(
                content=args.content,
                agent_id=args.agent,
                category=args.category,
                importance=args.importance,
                session_key=args.session
            )
            if memory_id:
                print(f"✅ Stored memory {memory_id}")
            else:
                print("❌ Failed to store memory")
        
        elif args.command == "recall":
            results = memory.recall_memories(
                query=args.query,
                agent_id=args.agent,
                limit=args.limit,
                min_similarity=args.min_similarity
            )
            
            if not results:
                print("No relevant memories found.")
                return
            
            print(f"\n🧠 Found {len(results)} relevant memories:\n")
            for i, mem in enumerate(results, 1):
                sim_str = f"[{mem['similarity']*100:.0f}%]" if mem.get('similarity') else ""
                print(f"{i}. {sim_str} ({mem['agent_id']})")
                print(f"   {mem['content'][:100]}{'...' if len(mem['content']) > 100 else ''}")
                print(f"   📅 {mem['timestamp']}")
                print()
        
        elif args.command == "list":
            # Simple query to get recent memories
            import sqlite3
            conn = sqlite3.connect(memory.db_path)
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            
            query = "SELECT id, content, agent_id, timestamp, category, importance FROM memories"
            params = []
            
            if args.agent:
                query += " WHERE agent_id = ?"
                params.append(args.agent)
            
            if args.category:
                if args.agent:
                    query += " AND category = ?"
                else:
                    query += " WHERE category = ?"
                params.append(args.category)
            
            query += " ORDER BY timestamp DESC LIMIT ?"
            params.append(args.limit)
            
            cursor.execute(query, params)
            
            print(f"\n📋 Recent Memories:\n")
            for row in cursor.fetchall():
                importance_emoji = "🔴" if row['importance'] >= 8 else "🟡" if row['importance'] >= 5 else "⚪"
                print(f"{importance_emoji} ID {row['id']} | {row['agent_id']} | {row['category']}")
                print(f"   {row['content'][:80]}{'...' if len(row['content']) > 80 else ''}")
                print(f"   📅 {row['timestamp']}")
                print()
            
            conn.close()
        
        elif args.command == "stats":
            stats = memory.get_memory_stats()
            
            print("\n📊 Alex Corp Local Memory Statistics\n")
            print(f"Total Memories: {stats['total_memories']}")
            print(f"User Profile Facts: {stats['user_facts']}")
            print(f"Database Size: {stats['db_size_mb']} MB")
            print()
            
            if stats['by_agent']:
                print("By Agent:")
                for agent, count in stats['by_agent'].items():
                    print(f"  • {agent}: {count}")
                print()
            
            if stats['by_category']:
                print("By Category:")
                for cat, count in stats['by_category'].items():
                    print(f"  • {cat}: {count}")
            print()
        
        elif args.command == "profile":
            if args.profile_command == "add":
                memory.add_user_fact(
                    fact=args.fact,
                    category=args.category,
                    confidence=args.confidence
                )
                print(f"✅ Added user fact: {args.fact}")
            
            elif args.profile_command == "show":
                profile = memory.get_user_profile()
                print("\n👤 User Profile:\n")
                for category, facts in profile.items():
                    if facts:
                        print(f"{category.upper()}:")
                        for fact in facts[:10]:  # Limit to 10 per category
                            print(f"  • {fact}")
                        print()
        
        elif args.command == "cleanup":
            deleted = memory.cleanup_old_memories(days=args.days)
            print(f"🧹 Cleaned up {deleted} old memories")
        
        elif args.command == "delete":
            memory.delete_memory(args.id)
            print(f"🗑️ Deleted memory {args.id}")
    
    except KeyboardInterrupt:
        print("\n\nInterrupted.")
    finally:
        memory.close()


if __name__ == "__main__":
    main()
