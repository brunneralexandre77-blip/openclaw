# 🧠 Alex Corp Local Memory System

**100% Local, Privacy-First Memory System for OpenClaw Agents**

This system provides long-term memory capabilities for Alex Corp agents using only local resources - no data ever leaves your Mac Mini.

---

## 🎯 Features

| Feature | Description | Status |
|---------|-------------|--------|
| **Local Memory** | SQLite-based storage with semantic search | ✅ Active |
| **Prompt Guard** | 577+ pattern injection protection | ✅ Installed v3.2.0 |
| **QMD Skill** | Local markdown document search | ✅ Installed |
| **Embeddings** | Ollama-powered local embeddings | ✅ Using Llama 3.1 |
| **Secure Stack** | Combined security + memory layer | ✅ Ready |

---

## 📁 File Structure

```
/Users/milfred/.openclaw/workspace/local_memory/
├── memory_system.py          # Core memory system
├── openclaw_integration.py   # OpenClaw agent hooks
├── secure_stack.py           # Combined security + memory
├── memory_cli.py            # Command-line interface
├── schema.sql               # Database schema
├── test_memory.py           # Test suite
└── README.md               # This file
```

---

## 🚀 Quick Start

### 1. CLI Usage

```bash
cd /Users/milfred/.openclaw/workspace/local_memory

# Store a memory
python3 memory_cli.py store "User prefers concise answers" --agent milfred --importance 8

# Recall memories
python3 memory_cli.py recall "user preferences" --agent milfred

# Add user profile fact
python3 memory_cli.py profile add "Alex is based in Switzerland" --category fact

# View statistics
python3 memory_cli.py stats
```

### 2. Python API

```python
from local_memory.memory_system import LocalMemorySystem

memory = LocalMemorySystem()

# Store
memory.store_memory(
    content="Important decision",
    agent_id="milfred",
    importance=8
)

# Recall
results = memory.recall_memories("what was decided", agent_id="milfred")
```

### 3. OpenClaw Agent Integration

```python
from local_memory.openclaw_integration import create_memory_hook

class MyAgent:
    def __init__(self):
        self.memory = create_memory_hook("my_agent_id")
    
    def process(self, user_input):
        # Inject relevant context
        context = self.memory.before_turn(user_input)
        
        # Generate response
        response = ai.generate(user_input, context=context)
        
        # Store interaction
        self.memory.after_turn(user_input, response)
        
        return response
```

### 4. Secure Stack (Prompt Guard + Memory)

```python
from local_memory.secure_stack import create_secure_agent

agent = create_secure_agent("milfred")

# Process with security checks
safe_input, report = agent.process_user_input(user_input)

if report["action_taken"] == "block":
    return "Security alert: Input blocked"

# Generate and check output
response = ai.generate(safe_input)
is_safe, final_output = agent.check_output_safety(response)

# Store
agent.store_interaction(user_input, final_output)
```

---

## 🛡️ Security Stack

### Prompt Guard v3.2.0

**Installed:** ✅

- **577+ patterns** for injection detection
- **11 SHIELD categories** (prompt, tool, memory, MCP, etc.)
- **Multi-language support** (10 languages)
- **Tiered loading** (Critical/High/Medium patterns)
- **Offline operation** - no network required

**Test:**
```python
from prompt_guard import PromptGuard
guard = PromptGuard()
result = guard.analyze("user input here")
print(result.severity)  # SAFE, LOW, MEDIUM, HIGH, CRITICAL
```

### QMD Skill

**Installed:** ✅

- **Local document search** for markdown files
- **BM25 + vector search** (hybrid)
- **Collections** for organizing documents

**Usage:**
```bash
# Add document collection
qmd collection add /path/to/docs --name alex_docs --mask "**/*.md"

# Search
qmd search "trading strategy" -c alex_docs
```

---

## 📊 Dashboard Integration

The dashboard now includes a **🧠 Memory** tab showing:
- Total memories stored
- User profile facts
- Memories by agent
- Quick search interface
- CLI command reference

**URL:** http://localhost:8501

---

## 💾 Data Storage

All data stored locally at:
```
~/.openclaw/memory/alex_memory.db
```

**Privacy:**
- ✅ No cloud connection required
- ✅ No API keys for core functionality
- ✅ Embeddings generated locally via Ollama
- ✅ Full control over your data

---

## 🔄 Comparison: Local vs Supermemory

| Aspect | Local Memory | Supermemory Cloud |
|--------|--------------|-------------------|
| **Cost** | $0 forever | $10-20/month |
| **Privacy** | 100% local | Cloud-based |
| **Speed** | Fast (local) | Network latency |
| **Setup** | Manual | Plug & play |
| **Offline** | ✅ Yes | ❌ No |
| **Embeddings** | Ollama (local) | Cloud API |

---

## 🧪 Testing

```bash
cd /Users/milfred/.openclaw/workspace/local_memory

# Run all tests
python3 test_memory.py

# Test secure stack
python3 secure_stack.py
```

---

## 📈 Database Schema

### Tables

1. **memories** - Core conversation memories with embeddings
2. **user_profile** - Persistent user facts and preferences
3. **agent_context** - Recent context per agent
4. **conversation_summaries** - Long-term summaries
5. **memory_access_log** - Usage analytics

### Full-Text Search

SQLite FTS5 enabled for fast text search even without embeddings.

---

## 🔧 Configuration

### Environment Variables

```bash
# Ollama URL (default: http://localhost:11434)
export OLLAMA_URL="http://localhost:11434"

# Optional: Custom DB path
export MEMORY_DB_PATH="/custom/path/memory.db"
```

### Ollama Models

The system uses your existing Llama 3.1 8B model for embeddings:

```bash
# Verify model is available
ollama list

# Should show: llama3.1:8b
```

---

## 🎯 Recommended Usage

| Agent | Memory System | Prompt Guard | QMD |
|-------|--------------|--------------|-----|
| **Trading Bot** | ✅ Local only | ✅ Yes | ❌ No |
| **Milfred** | ✅ Local only | ✅ Yes | ✅ Yes |
| **Security** | ✅ Local only | ✅ Yes | ❌ No |
| **Lead Gen** | ✅ Local only | ✅ Yes | ✅ Yes |
| **Content** | ✅ Local only | ✅ Yes | ✅ Yes |

---

## 🚨 Security Notes

1. **Never use cloud memory for trading** - strategies must stay local
2. **Prompt Guard is active on all agents** - blocks injection attempts
3. **QMD searches your documents only** - no external data
4. **Regular backups** - SQLite DB is just a file

---

## 📞 Support

For issues or questions:
1. Check logs in dashboard
2. Run test_memory.py for diagnostics
3. Verify Ollama is running: `ollama list`

---

**Built for Alex Corp** | **100% Private** | **Zero Cloud Dependencies**
