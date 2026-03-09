# 📊 Alex Corp Dashboard - System Overview
# Last Updated: 2026-02-15

## 🏢 ORGANIZATION STRUCTURE

### Executive Layer
- 👤 **Alex Brunner** - CEO (Human)
- 🔹 **Milfred** - Chief of Staff (AI Agent - Kimi K2.5)
  - Coordinates all departments
  - Routes tasks to sub-agents
  - Main interface for Alex

### Sub-Agents (Hierarchical)
| Agent | Role | Model | Status | Tools |
|-------|------|-------|--------|-------|
| **Executive Assistant** | Travel/Reservations | Kimi K2.5 | 🟢 Active | Vapi.ai, Calendar, Memory |
| **Trading Bot** | Futures Trading | Kimi K2.5 | 🟢 Active | Binance API |
| **Content Agent** | AI Persona/Images | Leonardo/Replicate | 🟢 Active | Midjourney, LoRA |
| **Security Agent** | System Monitoring | Llama 3.1 | 🟢 Active | Scanning Tools |
| **Lead Gen Agent** | Phone/Email | Qwen 2.5 | 🟡 Standby | Vapi.ai, Email |

---

## 🧠 AI MODELS & CAPABILITIES

### Cloud Models (API)
| Model | Provider | Use Case | Cost |
|-------|----------|----------|------|
| **Kimi K2.5** | Moonshot | Complex reasoning, trading, calls | ~$10/day busy |
| **Claude 3.5 Sonnet** | Anthropic | Advanced analysis, research | Pay-per-use |
| **GPT-4** | OpenAI | Backup for complex tasks | Pay-per-use |

### Local Models (Mac Mini)
| Model | Size | Speed | Use Case |
|-------|------|-------|----------|
| **Qwen 2.5** | 14B (9GB) | Fast | Cost-saving, routine tasks |
| **Llama 3.1** | 8B (4.9GB) | Fast | Embeddings, simple QA |

### Model Routing Strategy
- **Complex/Trading:** Kimi K2.5
- **Research/Analysis:** Claude 3.5
- **Routine/Simple:** Qwen 2.5 (local, FREE)
- **Embeddings:** Llama 3.1 (local, FREE)

---

## 🔧 INTEGRATED SERVICES & APIs

### Communication
| Service | Purpose | Cost | Status |
|---------|---------|------|--------|
| **Telegram** | Primary chat | Free | ✅ Active |
| **Gmail** | Email access | Free | ✅ Active |
| **Vapi.ai** | Phone calls | Pay-per-minute | ✅ Active |
| **ElevenLabs** | Voice (Chris) | $5-20/month | ✅ Active |

### Trading & Finance
| Service | Purpose | Capital | Status |
|---------|---------|---------|--------|
| **Binance Futures** | Trading | $1,251 | ✅ Active |
| **Trading Bot** | Automation | - | ✅ Running |

### AI Content Generation
| Service | Purpose | Model | Cost | Status |
|---------|---------|-------|------|--------|
| **Midjourney** | Character creation | V6 | $30/mo | ✅ Active |
| **Leonardo.ai** | Image generation | Phoenix | $12/mo | ✅ Active |
| **Replicate** | LoRA training | Flux | Pay-per-use | 🟡 Setup pending |
| **Stable Diffusion** | Local generation | SD 1.5 | FREE | ✅ Installed |

### Research & Data
| Service | Purpose | Type | Status |
|---------|---------|------|--------|
| **Brave Search** | Web search | API | ✅ Active |
| **Web Fetch** | Page extraction | Tool | ✅ Active |

### Cloud Infrastructure
| Service | Purpose | Cost | Status |
|---------|---------|------|--------|
| **OpenClaw Gateway** | Agent framework | FREE | ✅ Running |
| **Ollama** | Local LLMs | FREE | ✅ Running |
| **n8n** | Workflow automation | $20/mo | ✅ Active |

---

## 💾 DATA STORAGE

### Local Storage (Mac Mini)
```
/Users/milfred/
├── AlexCorp/
│   ├── AI_Content/          # Generated images/videos
│   ├── Business/            # Contracts, documents
│   ├── Agents/              # Agent-specific files
│   │   ├── Trading/
│   │   ├── Security/
│   │   ├── Content/
│   │   └── ExecutiveAssistant/
│   └── Documents/
│       ├── Uploads/
│       ├── General/
│       ├── Travel/
│       ├── Business/
│       └── Personal/
│
└── .openclaw/
    ├── credentials/         # API keys (encrypted)
    ├── memory/             # SQLite databases
    └── workspace/          # Scripts & tools
```

### Memory Systems
| System | Type | Size | Purpose |
|--------|------|------|---------|
| **alex_memory.db** | SQLite | 2.65 MB | Long-term memories |
| **executive_assistant.db** | SQLite | - | Travel & preferences |
| **trading_memory.db** | SQLite | - | Trading history |

---

## 🔄 DATA FLOW EXAMPLES

### Phone Call Workflow
```
Alex calls → Vapi.ai receives → ElevenLabs (Chris voice) answers
    ↓
Conversation recorded → Transcript saved to Local Memory
    ↓
Actions extracted → Posted to Telegram
    ↓
Milfred executes → Updates dashboard
```

### Image Generation Workflow
```
Prompt crafted → Leonardo/Replicate API generates
    ↓
Images saved → /AlexCorp/AI_Content/Images/
    ↓
Selected for posting → Scheduled to social media
    ↓
Performance tracked → Memory updated
```

### Trading Workflow
```
Market data → Trading Bot analyzes (Kimi K2.5)
    ↓
Signal detected → Position opened on Binance
    ↓
SL/TP set → Position monitored
    ↓
P&L tracked → Dashboard updated
    ↓
Daily report → Telegram notification
```

### Document Management Workflow
```
Upload via Dashboard/Telegram → Saved to local folders
    ↓
Auto-categorized → Routed to appropriate agent
    ↓
Indexed for search → Available for retrieval
```

---

## 📊 SYSTEM STATUS

### 🟢 Active Systems
- OpenClaw Gateway
- Ollama (Local LLMs)
- Trading Bot
- Memory System
- Brave Search
- Telegram Integration
- Binance API

### 🟡 Pending Setup
- Replicate LoRA training
- Executive Assistant full deployment
- Claude API integration (pending key)

### 🔴 Known Issues
- Chrome Browser Extension (intermittent disconnects)
- Leonardo API (model compatibility issues)

---

## 🔌 API ENDPOINTS (Internal)

| Service | URL | Status |
|---------|-----|--------|
| OpenClaw Gateway | http://localhost:39217 | ✅ Active |
| Ollama API | http://localhost:11434 | ✅ Active |
| Dashboard | http://localhost:8501 | ✅ Active |
| n8n | https://alexbrunner.app.n8n.cloud | ✅ Active |

---

## 💰 MONTHLY COSTS

| Service | Cost | Notes |
|---------|------|-------|
| Midjourney | $30 | Character creation |
| Leonardo.ai | $12 | Image generation (already paid yearly) |
| ElevenLabs | $5-20 | Voice synthesis |
| n8n Cloud | $20 | Workflow automation |
| Kimi K2.5 API | ~$10/day | Complex tasks (~$300/mo busy days) |
| Binance Trading | - | $1,251 deployed capital |
| **Total Active** | **~$360/mo** | + Trading capital |

---

## 📅 MAINTENANCE SCHEDULE

### Automated
- **Weekly:** Update check (Mondays 9 AM)
- **Daily:** Trading bot monitoring
- **Real-time:** Memory sync, agent status

### Manual
- **Monthly:** Review API costs
- **Quarterly:** Model updates, security audit

---

Last Updated: 2026-02-15 20:15 CET
Updated By: Milfred (Chief of Staff)
Next Review: 2026-02-22

---

## 🎨 REPLICATE INTEGRATION (Added 2026-02-15)

### Status: ✅ ACTIVE

**Service:** Replicate API  
**Purpose:** LoRA training for AI character consistency  
**API Token:** Saved and ready  
**Cost Model:** Pay-per-use (no subscription)

### Capabilities
- ✅ LoRA model training (~$1.85 per character)
- ✅ FLUX.1 image generation
- ✅ Character consistency 95%+
- ✅ Unlimited scene generation
- ✅ Commercial license

### Tomorrow's Plan
1. **Input:** 30 Midjourney images of your character
2. **Process:** Automated LoRA training (20-30 min)
3. **Output:** Trained model for consistent character generation
4. **Scale:** Generate 365+ images for social media

### Cost Projection
| Item | Cost | Notes |
|------|------|-------|
| LoRA Training | $1.85 | One-time per character |
| 365 Images | ~$11 | ~$0.03 per generation |
| **Total** | **~$13** | vs $360/year Midjourney |

### Scripts Ready
- `replicate_lora_training.py` - Automated training and generation
- Credentials saved in: `~/.openclaw/credentials/services/`

