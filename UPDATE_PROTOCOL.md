# UPDATE PROTOCOL - Changes to Dashboard & Mission Control
**Date:** February 23, 2026  
**Purpose:** Ensure all agreements and changes are systematically documented

---

## THE PROBLEM

**What you identified:**
> "Make sure there is a process that, for everything we discussed and agreed on and changed, will always be updated in the dashboard and mission control."

**Current gaps:**
- Changes made in conversation not reflected in documentation
- Dashboard showing outdated information
- Mission Control (Plane) not updated with new agents/tools
- Memory files incomplete

---

## THE SOLUTION: 5-Step Update Protocol

### TRIGGER: Any time we agree on or change something

```
AGREEMENT/CHANGE MADE
         ↓
    ┌─────────────────────────────────────────────────────┐
    │         STEP 1: IMMEDIATE DOCUMENTATION             │
    │  Update memory/YYYY-MM-DD.md with:                  │
    │  - What was decided                                 │
    │  - Who decided it                                   │
    │  - Implementation status                            │
    └─────────────────────────────────────────────────────┘
                          ↓
    ┌─────────────────────────────────────────────────────┐
    │         STEP 2: DASHBOARD UPDATE                    │
    │  Update alex_corp_dashboard_feb23_update.py:        │
    │  - Agent list (add/remove agents)                   │
    │  - Tools list (add/remove tools)                    │
    │  - Capital amounts (live from Binance)              │
    │  - New features/capabilities                        │
    │  - API status changes                               │
    └─────────────────────────────────────────────────────┘
                          ↓
    ┌─────────────────────────────────────────────────────┐
    │         STEP 3: MISSION CONTROL (PLANE)             │
    │  Update Plane project:                              │
    │  - New tasks created                                │
    │  - Task status changes (To Do → In Progress → Done) │
    │  - New agents added to system                       │
    │  - Documentation linked                             │
    └─────────────────────────────────────────────────────┘
                          ↓
    ┌─────────────────────────────────────────────────────┐
    │         STEP 4: LONG-TERM MEMORY                    │
    │  Update MEMORY.md if:                               │
    │  - New agent added                                  │
    │  - Major system change                              │
    │  - New recurring process (e.g., 7-point briefing)   │
    │  - Access/credentials changed                       │
    └─────────────────────────────────────────────────────┘
                          ↓
    ┌─────────────────────────────────────────────────────┐
    │         STEP 5: PARKING LOT (IF APPLICABLE)         │
    │  Add to parking-lot/ideas.md if:                    │
    │  - Future idea discussed                            │
    │  - Deferred task                                    │
    │  - "Let's think about this later" item              │
    └─────────────────────────────────────────────────────┘
                          ↓
              CONFIRMATION TO USER
              "✅ Updated in [locations]"
```

---

## UPDATE CHECKLIST (Use Every Time)

### When We Add/Change an Agent:
- [ ] Update AGENTS.md
- [ ] Update Dashboard (alex_corp_dashboard_feb23_update.py)
- [ ] Update Plane (add agent to organization)
- [ ] Update daily memory file
- [ ] Update MEMORY.md (if major agent)
- [ ] Notify user: "✅ Agent added to dashboard and Plane"

### When We Add/Change Tools:
- [ ] Update Dashboard tools list
- [ ] Update System Architecture diagram
- [ ] Update API status table
- [ ] Update daily memory file
- [ ] Notify user: "✅ Tools updated in dashboard"

### When Capital/Financial Changes:
- [ ] Update Dashboard (live from Binance)
- [ ] Update Gordon configuration
- [ ] Update daily memory file
- [ ] Update MEMORY.md
- [ ] Notify user: "✅ Capital updated - now showing live data"

### When We Agree on a New Process:
- [ ] Update daily memory file (decision logged)
- [ ] Update MEMORY.md (if recurring)
- [ ] Update Plane (create task if actionable)
- [ ] Notify user: "✅ Process documented in memory"

### When We Add to Parking Lot:
- [ ] Add to parking-lot/ideas.md
- [ ] Create detailed plan document if needed
- [ ] Update daily memory file
- [ ] Notify user: "✅ Added to parking lot as Idea #[number]"

---

## DOCUMENTATION LOCATIONS

### 1. Daily Memory (ALWAYS UPDATE)
**File:** `memory/2026-02-23.md`  
**What:** Raw log of today's activities, decisions, changes  
**When:** After every significant conversation  
**Format:**
```markdown
## [TIME] - [TOPIC]

**Decision:** [What was agreed]
**Action:** [What was done]
**Status:** [Complete/In Progress/Logged]
**Files Updated:** [Which files changed]
```

### 2. Alex Corp Dashboard (UPDATE FOR SYSTEM CHANGES)
**File:** `alex_corp_dashboard_feb23_update.py`  
**What:** Live dashboard showing current state  
**When:** Agents, tools, capital, or APIs change  
**Sections:**
- Agent list with capabilities
- Tools matrix
- API status
- Capital (live from Binance)
- Recent updates

### 3. Mission Control / Plane (UPDATE FOR TASKS)
**URL:** http://localhost:3000  
**What:** Project management, tasks, organization  
**When:** New tasks, status changes, new agents  
**How:** I access via API or you manually update

### 4. MEMORY.md (UPDATE FOR MAJOR CHANGES)
**File:** `MEMORY.md`  
**What:** Long-term memory, curated knowledge  
**When:** Major decisions, new systems, key learnings  
**Format:** Structured, organized by topic

### 5. Parking Lot (UPDATE FOR FUTURE IDEAS)
**File:** `parking-lot/ideas.md`  
**What:** Future ideas and deferred tasks  
**When:** Ideas discussed but not immediate priority  
**Format:** Numbered list with details

---

## AUTOMATION RULES

### Rule 1: After Every Agreement
**I MUST:**
1. Write to memory file immediately
2. Say: "✅ Documenting this in memory"
3. Update relevant dashboard sections
4. Confirm: "Updated in [locations]"

### Rule 2: After Implementation
**I MUST:**
1. Mark task complete in Plane
2. Update dashboard to reflect live status
3. Update MEMORY.md if permanent change
4. Say: "✅ Implementation complete, dashboard updated"

### Rule 3: End of Session
**I MUST:**
1. Review memory file for completeness
2. Update any missing dashboard elements
3. Summarize: "Today I updated: [list]"
4. Confirm next steps

---

## TEMPLATE CONFIRMATION MESSAGE

After every significant change, I will say:

```
✅ UPDATED: [Brief description of change]

Documentation:
- Daily Memory: memory/2026-02-23.md
- Dashboard: alex_corp_dashboard_feb23_update.py
- [If applicable] Plane: [task/agent updated]
- [If applicable] MEMORY.md: [section updated]
- [If applicable] Parking Lot: Idea #[number]

Live Status:
- [What changed and current state]
```

---

## EXAMPLES FROM TODAY

### Example 1: Gordon Capital Update
**Change:** Added $2,000 to trading capital  
**Action:**
- ✅ Updated enhanced_trader.py ($1,247 → $3,247)
- ✅ Updated Dashboard (live balance from Binance)
- ✅ Updated daily memory file
- ✅ Updated Agent profile in Dashboard
- ✅ Confirmed: "Gordon now configured for $3,247"

### Example 2: New Parking Lot Idea
**Change:** Added Sandboxing idea  
**Action:**
- ✅ Updated parking-lot/ideas.md
- ✅ Created detailed concept document
- ✅ Updated daily memory file
- ✅ Confirmed: "Added to Parking Lot as Idea #6"

### Example 3: TAAPI Integration
**Change:** Added TAAPI.IO for RSI data  
**Action:**
- ✅ Updated enhanced_trader.py with TAAPI client
- ✅ Updated Dashboard (APIs list, Gordon tools)
- ✅ Updated System Architecture diagram
- ✅ Updated daily memory file
- ✅ Confirmed: "TAAPI integrated, dashboard updated"

---

## QUALITY CHECK

Before ending any session, I will ask:

> "Have I updated all documentation for today's changes?"

And verify:
- [ ] Daily memory file complete
- [ ] Dashboard reflects current state
- [ ] Plane updated (if applicable)
- [ ] MEMORY.md updated (if major change)
- [ ] Parking lot updated (if ideas discussed)
- [ ] User confirmed all updates

---

## YOUR ROLE

**Help me by:**
1. **Reminding me:** "Did you update the dashboard?" if I forget
2. **Checking:** Glance at dashboard to verify it's current
3. **Confirming:** "Yes, I see it updated" or "Still showing old info"
4. **Flagging:** If something looks outdated

**I will:**
1. **Always document** - No exceptions
2. **Always confirm** - Tell you what I updated
3. **Always verify** - Check dashboard is live
4. **Always fix** - If something's missing, add it immediately

---

## COMMITMENT

**I commit to:**
- ✅ Document every agreement in real-time
- ✅ Update dashboard immediately after changes
- ✅ Confirm updates to you explicitly
- ✅ Never leave changes undocumented
- ✅ End every session with documentation summary

**This protocol is now active.**

---

*Created: February 23, 2026*  
*Purpose: Ensure systematic documentation of all changes*  
*Status: ACTIVE*
