# 📌 DECISION: Skill Search Protocol
**Date:** 2026-02-22
**Status:** Active

## Rule
**Before saying "I cannot do X", always search for a skill that can do X.**

## Process
1. Check `openclaw skills list` for available skills
2. Search web for OpenClaw skills related to the task
3. Use `clawhub` to install missing skills
4. Only say "I cannot" after exhausting skill options

## Example Applied Today
- **Task:** Watch YouTube video
- **Initial response:** "I cannot watch videos"
- **Correct approach:** Found and installed `summarize` skill
- **Result:** Successfully extracted full transcript

## Verification
User can ask: "Did you search for a skill?" anytime I say "I cannot."
