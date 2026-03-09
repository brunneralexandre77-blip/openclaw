

---

## 🎯 NEW CAPABILITIES & RESPONSIBILITIES (Feb 23, 2026)

**Source:** User skill expansion request
**Status:** ⏳ Logged for implementation
**Priority:** Mixed (some HIGH, some MEDIUM)

---

### Capability #1: Morning Calendar Assistant ⏰

**Schedule:** Every morning at 7:00 AM

**Tasks:**
1. Open calendar.google.com in Chrome browser
2. Check meetings for the day
3. Build prep doc with research on attendees
4. Gather context about each meeting
5. Schedule reminder task 15 minutes before each meeting

**Requirements:**
- Browser automation (Chrome/Playwright)
- Google Calendar API or scraping
- Research capabilities (LinkedIn, web search)
- Task scheduling integration
- Document creation

**Priority:** HIGH

---

### Capability #2: Weekly Goal & Mental Health Check-in 🧠

**Schedule:** Every Friday at 8:00 AM

**Tasks:**
1. Send check-in message about goals
2. Ask for progress updates
3. Ask about feelings toward goals
4. Identify biggest blocker
5. Ask about mental health and mood
6. Track everything in reviewable document

**Document Structure:**
```
/weeklys/2026-02-28.md
- Goals progress
- Blockers identified
- Mental health notes
- Mood tracking
- Action items
```

**Requirements:**
- Scheduled messaging
- Document generation
- Longitudinal tracking
- Mental health sensitivity

**Priority:** HIGH

---

### Capability #3: LLM Learning Plan (30-Day Curriculum) 📚

**Schedule:** Every morning at 7:00 AM

**Curriculum Design:**
- 30-day lesson plan on LLMs
- 1% improvement each day
- Brief daily document (7:00 AM delivery)
- Saved documents for review

**Sample 30-Day Structure:**
```
Week 1: Fundamentals
- Day 1: What are LLMs?
- Day 2: Transformers architecture
- Day 3: Tokenization
- Day 4: Attention mechanisms
- Day 5: Training basics
- Day 6: Inference optimization
- Day 7: Review & practice

Week 2-4: [Advanced topics, applications, hands-on]
```

**Requirements:**
- Curriculum design
- Daily content generation
- Document creation/scheduling
- Progress tracking

**Priority:** MEDIUM-HIGH

---

### Capability #4: Discord Content Creation Pipeline 🤖

**Platform:** Discord (multi-channel, multi-agent)

**Architecture:**
```
┌─────────────────┐
│ Tweet Alerts    │ ← Agent checks X every 2 hours
│ Channel         │   for AI trending tweets
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Research        │ ← Agent researches stories
│ Channel         │   behind the tweets
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Content         │ ← Agent turns stories into scripts
│ Channel         │   
└─────────────────┘
```

**Agent #1: Tweet Monitor**
- Schedule: Every 2 hours
- Source: X/Twitter API or scraping
- Target: AI-related trending tweets
- Output: Post to #tweet-alerts channel

**Agent #2: Researcher**
- Trigger: New tweet in #tweet-alerts
- Action: Deep research on topic/story
- Output: Post findings to #research channel

**Agent #3: Content Creator**
- Trigger: New research in #research channel
- Action: Create scripts/content from stories
- Output: Post to #content channel

**Requirements:**
- Discord bot setup
- X/Twitter API access
- Multi-agent orchestration
- Channel webhook integration
- Message passing between channels

**Priority:** MEDIUM

---

### Capability #5: Things 3 Morning Task Assistant ✅

**Schedule:** Every morning at 6:00 AM

**Tasks:**
1. Check to-do list in Things 3
2. Identify 1-3 tasks I can complete
   - Preference: Writing or research tasks
3. Complete the tasks
4. Create summary document of work done

**Integration Requirements:**
- Things 3 API (if available) or macOS automation
- Task parsing and selection logic
- Task execution capabilities
- Document generation

**Document Output:**
```
/daily-completions/2026-02-24.md
- Tasks reviewed: [list]
- Tasks completed: [list with details]
- Time spent: [duration]
- Notes: [any findings]
```

**Priority:** MEDIUM

---

## IMPLEMENTATION COMPLEXITY

| Capability | Complexity | Time to Build | Dependencies |
|------------|-----------|---------------|--------------|
| Calendar Assistant | HIGH | 8-12 hours | Browser automation, Google auth |
| Weekly Check-in | MEDIUM | 4-6 hours | Scheduling, document generation |
| LLM Learning Plan | LOW | 4-6 hours (one-time) | Curriculum design |
| Discord Pipeline | HIGH | 12-16 hours | Discord bot, X API, multi-agent |
| Things 3 Assistant | MEDIUM-HIGH | 6-10 hours | Things 3 integration/macOS automation |

**Total Estimated Effort:** 34-50 hours

---

## RECOMMENDED IMPLEMENTATION ORDER

1. **Weekly Check-in (#2)** - Easiest, high value, can start immediately
2. **LLM Learning Plan (#3)** - One-time curriculum build, then automated
3. **Things 3 Assistant (#5)** - Moderate complexity, daily value
4. **Calendar Assistant (#1)** - High complexity, high daily value
5. **Discord Pipeline (#4)** - Most complex, optional/advanced

---

## NOTES

These capabilities significantly expand my role from:
- **Current:** Reactive assistant (wait for requests)
- **Future:** Proactive Chief of Staff (anticipate needs, run routines)

This aligns with the "Alex Corp" vision of me as an autonomous executive assistant.

**Status:** All 5 capabilities logged and ready for implementation prioritization

---

*5 new capabilities logged - Feb 23, 2026*
