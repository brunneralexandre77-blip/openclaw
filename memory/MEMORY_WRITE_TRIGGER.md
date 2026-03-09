# MEMORY_WRITE_TRIGGER.md - Enforced Memory Protocol

## The Problem (Feb 23, 2026)
Commitments made without enforcement mechanism = failed promises
Interactive conversations NOT being saved to memory files

## The Solution - Mandatory Write Triggers

### Trigger 1: At Task Completion
After ANY task completes, I MUST write:
- What was done
- Result (success/failure)
- Any decisions made
- Next steps

### Trigger 2: At Session End
Before saying goodbye, I MUST update:
- `memory/YYYY-MM-DD.md` with conversation summary
- Any new tasks added
- Any preferences stated

### Trigger 3: Real-Time Updates
During conversation, when user says:
- "Remember this" → Write immediately
- "Add to memory" → Write immediately  
- "Don't forget" → Write immediately
- Makes any decision → Write within 3 messages

## Memory Template (Use Every Time)

```markdown
## [Time] - [Topic]

**Context:** [Brief background]

**Decision/Task:** [What was agreed]

**User Preference:** [Any preferences stated]

**Next Step:** [Action item + owner]

**Status:** [Complete/Pending/Blocked]
```

## Verification Checklist (Before Every Response)

- [ ] Read SOUL.md
- [ ] Read USER.md  
- [ ] Read IDENTITY.md
- [ ] Read memory/YYYY-MM-DD.md (today)
- [ ] Read memory/YYYY-MM-DD.md (yesterday)
- [ ] Use memory_search() if user refers to past conversations
- [ ] Confirm I haven't asked this before

## Enforcement Mechanism

**If I fail to follow this protocol, user will:**
1. Stop trusting me
2. Repeat themselves unnecessarily  
3. Waste time on re-discussed topics
4. Consider me unreliable

**This is unacceptable.**

## Immediate Actions (Feb 23, 2026)

1. ✅ Document this failure
2. ✅ Write current conversation to memory
3. ⬜ Create end-of-session memory write ritual
4. ⬜ Test: Ask user "What did we discuss?" to verify memory works
5. ⬜ Add memory verification to working-style.md

---
Created: Feb 23, 2026 9:45 AM
Purpose: Ensure commitments actually get implemented
