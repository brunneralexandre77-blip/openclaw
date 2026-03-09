# AI Infrastructure Update Guide
# Alex Corp - Keeping Systems Current

## Current Versions (as of 2026-02-15)

| Component | Current Version | Status | Auto-Update |
|-----------|----------------|--------|-------------|
| **OpenClaw** | 2026.2.12 | ✅ Running | Manual |
| **Ollama** | (via service) | ✅ Running | Manual |
| **Qwen 2.5** | 14B | ✅ Installed | Manual |
| **Llama 3.1** | 8B | ✅ Installed | Manual |

---

## How Updates Work

### **1. OpenClaw Updates**

**Current Status:** Manual update required

**How to update:**
```bash
# Method 1: Via CLI
openclaw update

# Method 2: Via Homebrew
brew upgrade openclaw

# Method 3: Manual download
# Visit: https://github.com/openclaw/openclaw/releases
```

**Will I auto-update?**
- ❌ No - Requires manual action
- ✅ I can CHECK for updates
- ✅ I can NOTIFY you when updates available
- ❌ Cannot install without permission

**Recommendation:** Check monthly for updates

---

### **2. Ollama Updates**

**Current Status:** Running as service

**How to update:**
```bash
# Via Homebrew
brew upgrade ollama

# Or download from
# https://ollama.com/download
```

**After update:**
```bash
# Restart service
launchctl unload ~/Library/LaunchAgents/ollama.plist 2>/dev/null
launchctl load ~/Library/LaunchAgents/ollama.plist 2>/dev/null
# Or simply
killall ollama
# Then restart from Applications
```

**Will models auto-update?**
- ❌ No - Models are static once downloaded
- ✅ I can check for newer model versions
- ✅ I can pull updates manually

---

### **3. Model Updates (Qwen, Llama)**

**Current Models:**
- Qwen 2.5 14B (~9GB)
- Llama 3.1 8B (~4.9GB)

**How to check for updates:**
```bash
# Check current
ollama list

# Pull latest version
ollama pull qwen2.5:14b
ollama pull llama3.1:8b

# Pull different versions
ollama pull qwen2.5:32b      # Larger model
ollama pull llama3.2:latest  # Latest Llama
```

**Newer models available:**
- **Qwen 2.5 32B** - Better quality, needs 18GB RAM
- **Llama 3.2** - Latest version from Meta
- **Llama 3.3 70B** - Best quality, needs 40GB+ RAM

**Recommendation:** Current models are good. Upgrade if you need better quality.

---

## 🔄 Automatic Update Checking

### **What I Can Do:**

**Option 1: Daily Check (Cron Job)**
```bash
# I can set up a daily check at 9 AM
# You get notification if updates available
```

**Option 2: Manual Check**
```bash
# Run this anytime:
bash /Users/milfred/.openclaw/workspace/check-updates.sh
```

**Option 3: I Monitor During Sessions**
- When you talk to me, I can check versions
- Notify if updates available
- Ask before installing

---

## 📋 Update Schedule Recommendation

| Component | Check Frequency | Action |
|-----------|----------------|--------|
| OpenClaw | Weekly | Manual update if new version |
| Ollama | Monthly | Update if new features needed |
| Models | Quarterly | Update if performance issues |

---

## ⚠️ Important Notes

### **Before Updating:**
1. ✅ Check release notes for breaking changes
2. ✅ Backup important data
3. ✅ Test in non-production first
4. ✅ Ensure Mac Mini has stable power

### **After Updating:**
1. ✅ Verify all services restart
2. ✅ Test key functions
3. ✅ Check memory system
4. ✅ Verify trading bot status

---

## 🎯 Current Action Items

### **Immediate (Today):**
- ✅ All systems current
- ✅ No urgent updates needed

### **This Week:**
- ⏳ Set up automated update checking
- ⏳ Document current stable versions

### **This Month:**
- ⏳ Review OpenClaw release notes
- ⏳ Consider Qwen 2.5 32B upgrade

---

## 🔧 Quick Commands

```bash
# Check all versions
bash /Users/milfred/.openclaw/workspace/check-updates.sh

# Update OpenClaw
openclaw update

# Update Ollama
brew upgrade ollama

# Update models
ollama pull qwen2.5:14b
ollama pull llama3.1:8b

# Check what's running
ps aux | grep -E "openclaw|ollama"

# Restart services
launchctl unload ~/Library/LaunchAgents/ollama.plist
launchctl load ~/Library/LaunchAgents/ollama.plist
```

---

**Last Updated:** 2026-02-15  
**Next Review:** 2026-02-22
