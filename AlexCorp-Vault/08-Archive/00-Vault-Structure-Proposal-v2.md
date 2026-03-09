# 📁 UPDATED Obsidian Vault Structure - Alex Corp
**Version:** 2.0 (Incorporating Agent System & Goals)

---

## 🗂️ COMPLETE FOLDER STRUCTURE

### **00-Inbox/**
- **Purpose:** Quick capture of new ideas, tasks, links
- **Rule:** Review weekly, move items to proper folders
- **Files:** `Inbox.md` (template with processing instructions)

---

### **01-Daily/**
- **Purpose:** Daily notes and briefings
- **Naming:** `2026-02-22.md`, `2026-02-23.md`
- **Content:** What happened, decisions made, agent activities

---

### **02-Projects/**
**Active Projects (Alex Corp):**
- `Trading Bot.md` — Strategy, positions, P&L, decisions
- `Instagram @lara_livingthedream.md` — Content, growth, metrics
- `Phone System (Vapi).md` — Config, scripts, numbers
- `Facebook Business Verification.md` — Status, documents
- `AI Girl Content.md` — Hedra/Kling, scripts, videos
- `Agency Launch.md` — Future project (Lead Gen focus)

---

### **03-Goals-2026/**
**Yearly Goals & Tracking:**

From Plane/Mission Control integration:
- `00-Index.md` — Dashboard of all goals
- `Financial Goals.md` — Trading targets, revenue goals
- `Growth Goals.md` — Instagram, TikTok, follower targets
- `Productivity Goals.md` — Systems, automation targets
- `Personal Goals.md` — Health, habits, learning
- `Quarterly Reviews/` — Q1, Q2, Q3, Q4 progress

**Each goal file format:**
```markdown
# Goal: [Name]
**Target:** [Number/Metric]
**Deadline:** [Date]
**Status:** [On Track / At Risk / Off Track]

## Progress
- [ ] Milestone 1
- [ ] Milestone 2

## Linked Projects
- [[Project - X]]

## Notes
```

---

### **04-Agents/**
**Sub-Agent Documentation & Configuration:**

#### **Structure per Agent:**
```
04-Agents/
├── 00-Agent-Index.md              # Master list of all agents
├── 01-CCO/                        # Chief Commerce Officer
│   ├── CCO-Overview.md            # Role, responsibilities
│   ├── Lead-Gen-Agent.md          # Configuration, tools, KPIs
│   ├── Content-Agent.md           # Configuration, approval workflows
│   │   ├── Social-Media-Creator.md
│   │   └── Social-Media-Growth.md
│   └── Skills/
│       ├── linkedin-scraping.md
│       └── outreach-sequences.md
├── 02-CFO/                        # Chief Financial Officer
│   ├── CFO-Overview.md
│   ├── Trading-Bot-Agent.md       # Strategy, risk rules, P&L
│   ├── Accounting-Agent.md
│   └── Skills/
│       ├── binance-trading.md
│       └── bookkeeping.md
├── 03-COO/                        # Chief Operations Officer
│   ├── COO-Overview.md
│   ├── Process-Automation-Agent.md
│   ├── Quality-Assurance-Agent.md
│   └── Skills/
│       ├── n8n-workflows.md
│       └── monitoring.md
├── 04-IT-AI/                      # IT/AI Lead
│   ├── IT-AI-Overview.md
│   ├── Security-Agent.md
│   ├── Code-Agent.md
│   ├── Test-Agent.md
│   └── Skills/
│       ├── security-audit.md
│       └── deployment.md
└── 99-Templates/                  # Agent creation templates
    ├── Agent-Creation-Template.md
    ├── Skill-Definition-Template.md
    └── Agent-Handoff-Template.md
```

**Each Agent File Contains:**
- Role & Responsibilities
- Decision authority (full / partial / none)
- Tools & APIs access
- KPIs & success metrics
- Current status & health
- Recent activity log
- Escalation rules

---

### **05-Decisions/**
- `Decision - Memory System Fix.md`
- `Decision - Trading Strategy 2026-02-14.md`
- `Decision - Skill Search Protocol.md`
- **Template:** Date, context, decision, alternatives, owner, review date

---

### **06-People/**
- `Alex (CEO).md` — Preferences, goals, constraints, decision style
- `Milfred (Chief of Staff).md` — My role, protocols, commitments
- `Team & Contacts.md` — External contacts, vendors
- `Vendor Accounts.md` — ElevenLabs, Vapi, Binance, etc.

---

### **07-Resources/**
**Documentation & Guides:**
- `UGC Content Creation Guide.md`
- `OpenClaw Skills Reference.md`
- `Trading Strategies Reference.md`
- `Instagram Growth Tactics.md`
- `N8N Workflow Patterns.md`
- `API Documentation/` (folder)

---

### **08-Archive/**
**Completed/Cancelled:**
- `Mission Control (Cancelled).md`
- `Plane Integration (Dropped).md`
- `Bland.ai (Abandoned).md`
- `Old Project Notes/` (folder)

---

### **09-Systems/**
**Technical Configuration:**
- `Systems & Access.md` — URLs, ports, dashboard links
- `Cron Jobs Reference.md`
- `API Keys & Tokens.md` (⚠️ Sensitive)
- `OpenClaw Configuration.md`
- `N8N Workflows Index.md`
- `Agent Deployment Guide.md`

---

### **10-Skills-Library/**
**Reusable Agent Skills:**
```
10-Skills-Library/
├── README.md                      # How to use skills
├── Communication/
│   ├── telegram-messaging.md
│   └── email-drafting.md
├── Data/
│   ├── web-scraping.md
│   └── data-enrichment.md
├── Content/
│   ├── caption-writing.md
│   └── hashtag-research.md
├── Trading/
│   ├── technical-analysis.md
│   └── risk-calculation.md
└── Automation/
    ├── n8n-webhook-setup.md
    └── api-integration.md
```

---

### **99-Templates/**
- `Daily Note Template.md`
- `Project Template.md`
- `Decision Template.md`
- `Agent Creation Template.md`
- `Goal Template.md`
- `Meeting Notes Template.md`

---

## 🔗 KEY LINKAGES

### **Goals → Projects → Agents**
```
[03-Goals-2026/Financial Goals.md]
    ↓ linked to
[02-Projects/Trading Bot.md]
    ↓ executed by
[04-Agents/02-CFO/Trading-Bot-Agent.md]
```

### **Decisions → Everything**
- All major decisions link to relevant projects/agents
- Decisions tagged with `#decision` and `#irreversible` (if applicable)

### **Daily Notes → Permanent Records**
- Daily notes capture ephemeral decisions
- Important items moved to:
  - `05-Decisions/` (if it's a decision)
  - `02-Projects/` (if it's project-related)
  - `04-Agents/` (if it's agent-related)

---

## 📋 ANSWERS TO YOUR QUESTIONS

### **Q1: Where to save sub-agent info?**
**Answer:** `04-Agents/` folder
- Each agent gets a markdown file
- System prompts documented there
- Skills documented in `04-Agents/[Department]/Skills/`
- Tools/API access documented
- KPIs and monitoring defined

### **Q2: Where are system prompts, skills, tools saved?**
**Answer:** 
- **System prompts:** `04-Agents/[Agent-Name].md` → "System Prompt" section
- **Skills:** `04-Agents/[Department]/Skills/` AND `10-Skills-Library/`
- **Tools:** Listed in agent file + `07-Resources/API Documentation/`
- **Dashboard link:** `09-Systems/Systems & Access.md`

### **Q3: Where to save goals from Plane/Mission Control?**
**Answer:** `03-Goals-2026/` folder
- Import all 27 goals from Plane
- Link goals to projects (e.g., Trading goal → Trading Bot project)
- Track quarterly progress
- Review and update in weekly briefings

---

## ✅ NEXT STEPS

1. **Rename vault** to `AlexCorp-Vault` (remove spaces)
2. **Create folder structure** as above
3. **Migrate existing files** to proper locations
4. **Import Plane goals** into `03-Goals-2026/`
5. **Document agents** in `04-Agents/`
6. **Configure OpenClaw** to index the vault
7. **Restart OpenClaw**

---

**Approve this structure?**
- ✅ Yes, proceed
- 🔄 Suggest changes
- ➕ Add more detail to specific section
