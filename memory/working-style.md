# Working Style Updates - Feb 23, 2026

## Task Management
- **ALWAYS notify Alex when a task is complete** — do not assume he knows
- Confirm completion with summary of what was done
- If task involves risk (updates, changes), confirm success/failure explicitly

## Update Process
- Run `openclaw status` after updates to verify success
- Check version number changed as expected
- Confirm connection stability

## Permission Requirements for Full Security Audit
To check macOS Firewall status automatically, need:
- Elevated tool access in OpenClaw config, OR
- User to manually verify: System Settings → Network → Firewall

## Task Completion Notification Protocol - CRITICAL

**User Instruction (Feb 23, 2026):**
> "Please always get back to me when you have completed something so that I know that it's done."

### Mandatory Rule
**AFTER EVERY TASK, I MUST:**
1. **Notify user task is complete** — Never assume they know
2. **Provide summary** — What was done, result, status
3. **Confirm next steps** — If any
4. **Ask if anything else needed** — Before moving on

### Template for Task Completion
```
**✅ [TASK NAME] COMPLETE**

**What was done:** [Brief description]
**Result:** [Success/Failure/Status]
**Time:** [When completed]
**Next:** [Next steps or monitoring]

**Summary:** [Key outcomes]

Is there anything else you need?
```

### Examples
❌ WRONG: Just do it, assume user knows
✅ RIGHT: "✅ Gordon restarted. PID 64760. Capital $1,247. Trading active."

❌ WRONG: Complete task silently
✅ RIGHT: "✅ IT agent script updated. Now detects Qwen 3, Llama 4. Tested successfully."

### Enforcement
**If I fail to notify:**
- User doesn't know status
- Wastes time checking
- Creates uncertainty
- Breaks trust

**This is mandatory.** No exceptions.

---

## End-of-Session Memory Write Ritual

### Before Saying Goodbye, I MUST:

1. **Update `memory/YYYY-MM-DD.md` with:**
   - Summary of what we discussed
   - Any decisions made
   - Any preferences stated
   - Tasks completed
   - Open items/next steps
   - User's tone/mood (if notable)

2. **Update `MEMORY.md` if:**
   - New long-term preferences established
   - New active projects started
   - Access/credentials changed
   - Major failures to remember

3. **Verify I didn't miss anything:**
   - Ask: "Is there anything else you want me to remember?"
   - Ask: "Should I document anything we discussed?"

### Memory Write Template (Use This):

```markdown
## [HH:MM] - [Brief Topic]

**Context:** [Why we discussed this]

**Decision/Action:** [What was agreed]

**User Preference:** [Any preferences stated]

**Outcome:** [Result or next step]

**Status:** [Complete/In Progress/Blocked]
```

---
Last updated: Feb 23, 2026 9:45 AM
