# Weekly Update Check System
# Alex Corp - AI Infrastructure Maintenance

## 📅 Schedule

| Event | Time | Action |
|-------|------|--------|
| **Weekly Check** | Every Monday 9:00 AM CET | System checks versions |
| **Daily Reminder** | Every day 10:00 AM CET | Reminder until confirmed |

---

## 🔄 How It Works

### **1. Monday 9 AM - Initial Check**
I run the update check and notify you:
- Check OpenClaw version
- Check Ollama status
- Check model versions
- Create status report

**You receive:** Telegram notification with update status

### **2. Daily 10 AM - Reminder (if not confirmed)**
If you haven't confirmed the check, I send reminder:
- Every day until you reply
- Includes instructions
- Tracks confirmation status

### **3. You Confirm**
**Option A:** Reply to me with "updates checked"

**Option B:** Run command:
```bash
bash /Users/milfred/.openclaw/workspace/confirm-update-check.sh
```

**Result:** Reminders stop until next Monday

---

## 📱 What You See

### **Telegram Notifications:**

**Monday 9 AM:**
```
📋 WEEKLY UPDATE CHECK

OpenClaw: 2026.2.12 ✓
Ollama: Running ✓
Qwen: 2.5 14B ✓
Llama: 3.1 8B ✓

Reply "updates checked" to confirm
```

**Daily Reminder (if not confirmed):**
```
⏰ UPDATE CHECK REMINDER

Still pending your confirmation.

Reply: "updates checked"
```

---

## 📧 Email Notifications

**Currently:** Via Telegram only

**If you want email too:**
Tell me your email and I can add it

---

## 🛠️ Manual Commands

### **Check Updates Now:**
```bash
bash /Users/milfred/.openclaw/workspace/check-updates-with-confirm.sh
```

### **Confirm Update Check:**
```bash
bash /Users/milfred/.openclaw/workspace/confirm-update-check.sh
```

### **View Update Log:**
```bash
cat /Users/milfred/.openclaw/logs/update-check.log
```

---

## 📊 Update Status Tracking

**Status File:** `/Users/milfred/.openclaw/logs/update-status.txt`

**States:**
- `pending_confirmation` - Waiting for you
- `confirmed` - You confirmed, reminders stopped

---

## 🎯 What Gets Updated

| Component | Current | Updates Via |
|-----------|---------|-------------|
| OpenClaw | 2026.2.12 | Manual - `openclaw update` |
| Ollama | Running | Manual - `brew upgrade ollama` |
| Qwen 2.5 | 14B | Manual - `ollama pull qwen2.5:14b` |
| Llama 3.1 | 8B | Manual - `ollama pull llama3.1:8b` |

---

## ⚠️ Important Notes

### **I Will NOT Auto-Install Updates**
- Security risk
- Could break systems
- Need your approval first

### **I Will Notify + Guide**
- Tell you updates available
- Provide installation commands
- Help verify after update

### **Persistent Reminders**
- Remind daily until confirmed
- Stop once you reply
- Restart next Monday

---

## ✅ How to Respond

**When you see the update notification:**

1. **Read the update status**
2. **Decide if you want to update anything**
3. **Reply to me:** "updates checked"
   - Or: "Update OpenClaw please"
   - Or: "Check complete, no updates needed"

4. **I confirm and stop reminders**

---

## 📋 Example Workflow

**Monday 9:00 AM:**
- 🤖 Me: "Weekly update check..."
- 👤 You: (busy, don't reply)

**Tuesday 10:00 AM:**
- 🤖 Me: "Reminder: Update check pending..."
- 👤 You: (still busy)

**Wednesday 10:00 AM:**
- 🤖 Me: "Reminder: Update check pending..."
- 👤 You: "updates checked"
- 🤖 Me: "✅ Confirmed! See you next Monday."

**Next Monday 9:00 AM:**
- 🤖 Me: "Weekly update check..." (cycle restarts)

---

## 🔧 Modify Settings

### **Change Check Time:**
Tell me: "Change update check to [day] at [time]"

### **Add Email Notifications:**
Tell me: "Also send update checks to [email]"

### **Disable Reminders:**
Tell me: "Stop update reminders" (not recommended)

---

**Created:** 2026-02-15  
**Next Check:** Monday 9:00 AM CET  
**Status:** Active ✅
