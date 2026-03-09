# Security Agent - Operating Procedures
## Agent Role: Infrastructure & Security Monitoring

---

## 📋 RESPONSIBILITIES

### 1. Daily Security Audits
- [ ] Check system for unauthorized access attempts
- [ ] Review SSH logs (`/var/log/auth.log` or `~/.openclaw/logs/`)
- [ ] Verify no suspicious processes running
- [ ] Check for unusual network connections

### 2. Cloudflare Security
- [ ] Monitor DDoS protection status
- [ ] Review firewall rules
- [ ] Check SSL certificate validity
- [ ] Verify DNS records haven't been tampered with

### 3. Trading Bot Security
- [ ] Verify Freqtrade is running with correct PID
- [ ] Check API keys are secure (no exposure in logs)
- [ ] Monitor for unusual trading activity
- [ ] Verify Telegram bot token security

### 4. Access Control
- [ ] Review who has access to:
  - Binance API credentials
  - Cloudflare API tokens
  - Telegram bot tokens
  - Vapi credentials

---

## 🛡️ CRITICAL SECURITY ITEMS

### API Keys Location (SECURE)
```
~/.openclaw/credentials/services/
├── binance-credentials.json
├── vapi-credentials.json
└── [other service credentials]
```

**DO NOT:**
- Share these files
- Commit to git
- Display in logs

### Cloudflare API Token
- **Location:** `~/.cloudflared/api_token.txt`
- **Permissions:** Pages Edit, Zone Edit, User Read
- **Last Updated:** February 27, 2026

### Domain Assets
| Domain | Provider | Security Status |
|--------|----------|-----------------|
| nouga.ai | Cloudflare | ✅ SSL Active |
| nougat.ai | (Not owned) | N/A |

---

## 📅 DAILY CHECKLIST

### Morning (8:00 AM)
```bash
# Check system uptime and load
uptime

# Check for failed login attempts
grep "Failed password" /var/log/auth.log 2>/dev/null | tail -5

# Verify Freqtrade running
ps aux | grep freqtrade | grep -v grep

# Check disk space (prevent DoS via disk full)
df -h | grep -E "Filesystem|/dev/disk"

# Check Cloudflare tunnel status
curl -s http://localhost:8080 > /dev/null && echo "Freqtrade UI: OK"
curl -s http://localhost:8502 > /dev/null && echo "Mission Control: OK"
```

### Evening (8:00 PM)
- Review day's security events
- Check for any alerts
- Update security log

---

## 🚨 SECURITY INCIDENT RESPONSE

### Level 1: Suspicious Activity
1. Document the activity
2. Notify Alex via Telegram
3. Monitor closely

### Level 2: Confirmed Breach Attempt
1. **IMMEDIATE:** Revoke exposed API tokens
2. Change all passwords
3. Restart services with new credentials
4. Full system audit
5. Notify Alex URGENTLY

### Level 3: Successful Breach
1. **ISOLATE** affected systems
2. Preserve logs for forensics
3. Notify Alex IMMEDIATELY
4. Do NOT attempt cleanup without approval

---

## 📞 ESCALATION CONTACTS

| Priority | Contact | Method |
|----------|---------|--------|
| **1** | Alex Brunner | Telegram: @alexbrunner |
| **2** | Alex Email | brunneralexandre77@gmail.com |
| **3** | Emergency | +41 79 467 13 58 |

---

## 🔐 SECURITY BEST PRACTICES

### Password Policy
- Minimum 12 characters
- Mix of uppercase, lowercase, numbers, symbols
- No dictionary words
- Unique per service

### API Key Rotation
- Binance: Every 90 days
- Cloudflare: Every 180 days
- Telegram: Every 365 days
- Vapi: Every 90 days

### Log Retention
- Security logs: 90 days
- Access logs: 30 days
- Trading logs: Permanent

---

## 📝 SECURITY LOG FORMAT

```markdown
## Security Log - YYYY-MM-DD

### System Status
- OS: [macOS version]
- Uptime: [X days]
- Last reboot: [date]

### Access Review
- SSH attempts: [number]
- Failed logins: [number]
- Successful logins: [number]

### Services Status
- Freqtrade: [Running/Stopped]
- Cloudflare Tunnel: [Active/Down]
- Mission Control: [Running/Stopped]

### Alerts
- [None / Describe any alerts]

### Actions Taken
- [List any security actions]

### Next Review
- [Next check date/time]
```

---

## 🔄 AUTOMATED SECURITY CHECKS

### Daily Cron (via OpenClaw)
```
Schedule: 0 8 * * * (8:00 AM daily)
Script: ~/.openclaw/workspace/security-daily-check.sh
Output: Telegram + Log file
```

### Weekly Deep Scan
```
Schedule: Sunday 2:00 AM
Script: ~/.openclaw/workspace/security-weekly-scan.sh
Output: Email report
```

---

## 📚 REFERENCE DOCUMENTS

- [Freqtrade Security Guide](~/freqtrade/SECURITY.md)
- [Cloudflare Security Best Practices](https://developers.cloudflare.com/fundamentals/reference/security-best-practices/)
- [Binance API Security](https://www.binance.com/en/support/faq/security)

---

**Last Updated:** February 27, 2026
**Agent:** Milfred
**Owner:** Alex Brunner
---

## 🛠️ AGENT TOOLS & SKILLS (Updated March 6, 2026)

### Active Skills

| Skill | Purpose | Usage |
|-------|---------|-------|
| **supermemory** | Long-term memory across conversations | Auto-recall, auto-capture |
| **qmd** | Search markdown notes/docs | `qmd query "search term"` |
| **prompt-guard** | Security against prompt injection | Runs automatically |
| **acp-router** | Route tasks to Claude/Codex/etc | `sessions_spawn` with ACP |

### Skill Management Process

**When adding new skills:**
1. Install skill via `openclaw skill install` or `npx clawhub install`
2. Configure API keys if required
3. Test functionality
4. Document in this file
5. Update dashboard
6. Train agents on usage

### Skill Usage Guidelines

**Supermemory:**
- Automatically saves all conversations
- Injects relevant context before AI responses
- Use for: Long-term knowledge retention

**QMD:**
- Index documents: `qmd collection add ~/path --name mydocs`
- Search: `qmd query "what did we discuss about trading?"`
- Use for: Document search, knowledge retrieval

**Prompt Guard:**
- Runs automatically on all inputs
- Blocks malicious prompts
- No manual action needed

