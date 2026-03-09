# Agent Memory & Roles Documentation Upgrade
**Idea Date:** February 23, 2026  
**Status:** Logged in Parking Lot  

---

## Current State

Memory is scattered across:
- MEMORY.md (main long-term memory)
- memory/YYYY-MM-DD.md (daily logs)
- AGENTS.md (brief agent descriptions)
- Individual agent code/prompts

**Problems:**
- ❌ Agent roles not clearly defined
- ❌ Tool access unclear
- ❌ Expectations ambiguous
- ❌ Handoff protocols undefined
- ❌ No single source of truth

---

## Proposed Solution

### 1. AGENTS_MASTER.md
**Comprehensive agent directory:**
```
AGENT: Gordon (Trading Bot)
├── Role: AI Trading Agent
├── Reports To: Milfred (Chief of Staff)
├── Capital: $1,262 (live from Binance) → $3,247 when funded
├── Tools:
│   ├── Binance API (Futures trading)
│   ├── TAAPI.IO (RSI indicators - FREE plan)
│   ├── Finnhub (Price data - FREE tier)
│   ├── Telegram Bot (@gordonagentbot)
│   └── Health monitoring scripts
├── Expectations:
│   ├── Execute 2-5 trades/day
│   ├── 5% risk per trade max
│   ├── Dynamic trailing stops (0.5% below peak)
│   ├── Telegram alerts for all trades
│   └── Daily P&L reporting
├── Deliverables:
│   ├── Trade execution
│   ├── Position monitoring
│   ├── Risk management
│   └── Profit/loss tracking
├── Escalation:
│   ├── Issues → Milfred
│   ├── Critical losses → Alex (CEO)
│   └── Technical errors → Auto-restart
└── Success Metrics:
    ├── Win rate >60%
    ├── Daily P&L positive
    └── Risk within limits
```

### 2. TOOLS_MATRIX.md
**Who can access what:**
| Tool | Gordon | Milfred | Content | Security | Executive |
|------|--------|---------|---------|----------|-----------|
| Binance API | ✅ Full | ✅ View | ❌ | ❌ | ❌ |
| TAAPI.IO | ✅ Full | ✅ View | ❌ | ❌ | ❌ |
| Telegram Bot | ✅ Alerts | ✅ All | ✅ Post | ✅ Alerts | ❌ |
| Midjourney | ❌ | ❌ | ✅ Full | ❌ | ❌ |
| Vapi.ai | ❌ | ❌ | ❌ | ❌ | ✅ Full |
| etc... | | | | | |

### 3. MEMORY_HIERARCHY.md
**How memory flows:**
```
Short-term (Session):
  └── Current conversation only
  
Daily (memory/YYYY-MM-DD.md):
  └── Today's activities, decisions
  
Long-term (MEMORY.md):
  ├── Agent configurations
  ├── Key decisions
  ├── Preferences
  └── Active projects
  
Master (AGENTS_MASTER.md):
  └── Roles, tools, expectations
```

### 4. HANDOFF_PROTOCOL.md
**When agents transfer work:**
```
Gordon → Milfred:
- Daily P&L summary
- Open positions
- Issues/alert

Milfred → Alex:
- Daily briefing (7-point)
- Decisions needed
- Strategic recommendations

Content → Milfred:
- Content calendar
- Performance metrics
- Issues
```

---

## Benefits

✅ **Clarity** - Everyone knows their role  
✅ **Efficiency** - No confusion about tools/access  
✅ **Accountability** - Clear expectations  
✅ **Scalability** - Easy to add new agents  
✅ **Onboarding** - New agents know the system  

---

## Implementation

**Time:** 3-4 hours  
**Steps:**
1. Audit current memory files
2. Interview each "agent" (document current state)
3. Create AGENTS_MASTER.md
4. Create TOOLS_MATRIX.md
5. Create HANDOFF_PROTOCOL.md
6. Update MEMORY.md structure
7. Document everything

---

## Priority

**Medium-High** - Will reduce confusion and improve efficiency  
**Do after:** More critical items (parking, TAAPI evaluation)  
**But before:** Adding more agents/complexity

---

*Added to Parking Lot: February 23, 2026*
