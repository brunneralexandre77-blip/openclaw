# 🤖 AI Models & Tools Registry
**Last Updated:** 2026-02-22
**Status:** Active monitoring

---

## 🧠 LANGUAGE MODELS

### Cloud-Based (API)

| Provider | Model | Version | Cost | Use Case | Status |
|----------|-------|---------|------|----------|--------|
| **Moonshot** | Kimi K2.5 | Latest | Low | Default reasoning | ✅ Active |
| **Moonshot** | Kimi K2 Thinking | Latest | Medium | Complex analysis | ✅ Active |
| **Anthropic** | Claude 3.5 Sonnet | Latest | Medium | Code, analysis | ✅ Available |
| **OpenAI** | GPT-4o | Latest | High | General tasks | ⚠️ Configured |
| **xAI** | Grok | Latest | Medium | Real-time info | ⚠️ Not tested |

### Local Models (Ollama)

| Model | Current | Latest Available | Status | Action |
|-------|---------|------------------|--------|--------|
| **Llama** | 3.1 (8B) | **4.0 (MoE)** | 🔴 Outdated | Upgrade planned |
| **Qwen** | 2.5 (14B) | **3.5** | 🔴 Outdated | Upgrade planned |

**Local Model Path:** `~/.ollama/models/`

---

## 🎨 IMAGE GENERATION TOOLS

### Primary Tools

| Tool | Type | Status | Best For |
|------|------|--------|----------|
| **Leonardo.ai** | Cloud API | ✅ Active | Character consistency, MYLARA |
| **Stable Diffusion** | Local | ✅ Installed | Uncensored generation |
| **Stable Diffusion WebUI** | Local GUI | ✅ Active | Easy experimentation |
| **Replicate** | Cloud API | ✅ Active | Photorealistic enhancement |

### Alternative/Backup Tools

| Tool | Type | Status | Notes |
|------|------|--------|-------|
| **ComfyUI** | Local workflow | 🟡 Installed | Advanced workflows |
| **Fooocus** | Local GUI | ❌ Not installed | Simplified SD |
| **InvokeAI** | Local GUI | ❌ Not installed | Professional features |

### Video Generation

| Tool | Type | Status | Issues |
|------|------|--------|--------|
| **Hedra** | Cloud API | ⚠️ Problematic | API rejects image inputs |
| **Kling** | Cloud API | ❌ Not working | Access denied |
| **Runway** | Cloud | ❌ Not configured | Could evaluate |
| **Pika** | Cloud | ❌ Not configured | Could evaluate |

---

## 🎙️ VOICE & AUDIO

| Tool | Purpose | Status | Details |
|------|---------|--------|---------|
| **ElevenLabs** | TTS Voice | ✅ Active | Chris voice, Vapi integration |
| **Vapi** | Phone system | ✅ Active | +41 79 467 13 58 |
| **OpenAI Whisper** | STT | ⚠️ Available | Local transcription |

---

## 🔧 DEVELOPMENT TOOLS

| Tool | Purpose | Status | Location |
|------|---------|--------|----------|
| **OpenClaw** | AI Gateway | ✅ Active | Port 39217 |
| **Antfarm** | Multi-agent workflows | ⚠️ Partial | Workflows failing |
| **N8N** | Automation | ✅ Active | Cloud instance |
| **Node.js** | Runtime | ✅ v25.6.1 | System |
| **Python** | Scripts | ✅ v3.9 | System |
| **Ollama** | Local LLMs | ✅ Running | Llama, Qwen |

---

## 📊 MONITORING & TRACKING

| Tool | Purpose | Status | Notes |
|------|---------|--------|-------|
| **Cron jobs** | Scheduled tasks | ✅ Active | 8+ jobs running |
| **Obsidian** | Knowledge base | ✅ Active | 75+ files |
| **Telegram** | Alerts | ✅ Active | Real-time notifications |

---

## 🆚 MODEL VERSION TRACKING

### Current Versions (2026-02-22)

| Model | Our Version | Latest | Released | Upgrade Priority |
|-------|-------------|--------|----------|------------------|
| Llama | 3.1 | **4.0** | 2025 | 🔴 High |
| Qwen | 2.5 | **3.5** | Feb 2026 | 🔴 High |
| Kimi | K2.5 | K2.5 | Current | 🟢 Current |
| Claude | 3.5 Sonnet | 3.5 Sonnet | Current | 🟢 Current |

### Version Monitoring Setup

**Responsible:** [[04-Agents/04-IT-AI/Model-Monitor-Agent|IT/AI Agent - Model Monitor]]

**Sources to Monitor:**
1. **Meta AI Blog** - https://ai.meta.com/blog/
2. **Qwen GitHub** - https://github.com/QwenLM/Qwen
3. **Ollama Library** - https://ollama.com/library
4. **Hugging Face** - https://huggingface.co/models

**Check Schedule:** Weekly (Sundays)
**Notification:** Telegram alert when new versions released

---

## 💡 RECOMMENDED NEW TOOLS TO EVALUATE

### Image Generation
- [ ] **Midjourney v7** - Best quality, expensive
- [ ] **Ideogram 2.0** - Text rendering
- [ ] **Flux** - Open source, high quality

### Video Generation
- [ ] **Runway Gen-3** - Professional video
- [ ] **Pika 2.0** - Fast generation
- [ ] **Luma Dream Machine** - Free tier available

### Local LLMs
- [ ] **DeepSeek v3** - Chinese, high performance
- [ ] **Mistral Large** - European, good performance
- [ ] **Gemma 2** - Google, lightweight

---

## 📝 CHANGE LOG

| Date | Change |
|------|--------|
| 2026-02-22 | Documented complete tool stack |
| 2026-02-22 | Added model version tracking |
| 2026-02-22 | Flagged Llama 4.0 and Qwen 3.5 as available |

---

*Tool registry maintained by IT/AI Agent*
*Update when new tools deployed or versions changed*
