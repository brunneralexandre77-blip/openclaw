# Agent Skills Inventory
## Last Updated: March 8, 2026

---

## System-Wide Skills

### Installed in ~/.claude/
| Skill | Location | Status | Used By |
|-------|----------|--------|---------|
| Get Shit Done (GSD) | ~/.claude/ | ✅ Active | All agents |
| History | ~/.claude/history.jsonl | ✅ Active | System |
| Settings | ~/.claude/settings.json | ✅ Active | System |

### Installed in ~/.openclaw/skills/
| Skill | Location | Status | Used By | Description |
|-------|----------|--------|---------|-------------|
| antfarm-workflows | ~/.openclaw/skills/ | ✅ Active | Milfred | Multi-agent workflows |
| claude-code-mcp | ~/.openclaw/skills/ | ✅ Active | Claude | MCP protocol control |
| elite-frontend-ux | ~/.openclaw/skills/ | ✅ Active | Claude | Frontend design |
| ui-ux-pro-max | ~/.openclaw/skills/ | ✅ Active | Claude | 50 styles, 21 palettes |

### Project-Specific Skills
| Skill | Project | Status | Used By |
|-------|---------|--------|---------|
| ui-ux-pro-max | nouga-website | ✅ Active | Claude |

### Global Extensions
| Extension | Location | Status | Purpose |
|-----------|----------|--------|---------|
| acpx | global | ✅ Active | ACP runtime |
| bluebubbles | global | ✅ Active | iMessage |
| copilot-proxy | global | ✅ Active | GitHub Copilot |
| device-pair | global | ✅ Active | Device pairing |
| diagnostics-otel | global | ✅ Active | Diagnostics |
| diffs | global | ✅ Active | Diff handling |
| discord | global | ✅ Active | Discord integration |
| feishu | global | ✅ Active | Feishu/Lark |
| google-antigravity-auth | global | ✅ Active | Google auth |
| google-gemini-cli-auth | global | ✅ Active | Gemini CLI |

---

## Agent-Specific Skills

### Claude (Development Agent)
**Skills Applied:**
- ✅ Get Shit Done (GSD) - Systematic workflow
- ✅ UI/UX Pro Max - 50 styles, 21 palettes
- ✅ Elite Frontend UX - Production-grade interfaces
- ✅ Claude Code MCP - Full tool access

**Currently Using:**
- GSD methodology for task completion
- UI/UX Pro Max for dashboard design
- MCP tools for file operations

### Milfred (Chief of Staff)
**Skills Applied:**
- ✅ Antfarm Workflows - Multi-agent orchestration
- ✅ Get Shit Done (GSD) - Task management

### Other Agents
| Agent | Primary Skills | Status |
|-------|---------------|--------|
| Ernst | Quality Assurance | Active |
| Gordon | Trading Algorithms | Active |
| Lara | Content Creation | Active |
| Eva | Executive Assistant | Active |

---

## Skills to Evaluate/Install

### Research Phase
| Skill | Source | Priority | Status |
|-------|--------|----------|--------|
| RTK (Token Optimization) | rtk-ai/rtk | High | ⏳ Pending |
| Ralph (Autonomous Loop) | frankbria/ralph | Medium | ⏳ Pending |
| Vibe Kanban | bloopai/vibe | Medium | ⏳ Pending |
| Claude Code Templates | davila7/templates | Medium | ⏳ Pending |
| Super Powers | openclaw | Medium | ⏳ Pending |
| Code Review Agent | Anthropic | High | ⏳ Pending |
| System Architect | Custom | High | ⏳ Pending |
| Figma Toolkit | Anthropic | Low | ⏳ Pending |
| Context 7 | Anthropic | Low | ⏳ Pending |
| Playwright CLI | openclaw | Low | ⏳ Pending |
| Obsidian | openclaw | Low | ⏳ Pending |
| Supabase | Research | Medium | ⏳ Pending |

---

## Usage Tracking

### This Session (March 8, 2026)
| Skill | Used For | Result |
|-------|----------|--------|
| Get Shit Done | Gantt view development | ✅ Success |
| UI/UX Pro Max | Dashboard styling | ✅ Applied |
| Elite Frontend UX | Component design | ✅ Applied |

---

## Dashboard Integration Needed

### Feature Request: Skills Visualization
Add to dashboard:
- [ ] System overview page showing all skills
- [ ] Per-agent skill assignment
- [ ] Skill usage statistics
- [ ] Installation status
- [ ] Quick activation/deactivation

### Location in Dashboard:
- **System → Skills Inventory**
- **AI → Agent Skills** (per agent)
- **Settings → Skill Management**

---

## Next Actions

1. ✅ Document all current skills (DONE)
2. ⏳ Add skills visualization to dashboard
3. ⏳ Install RTK for token optimization
4. ⏳ Install Ralph for autonomous loops
5. ⏳ Create Code Reviewer agent with dedicated skills
6. ⏳ Create System Architect agent

## NEW AGENT - March 9, 2026

### Hawk (Code Reviewer)
- **Status:** ✅ Active
- **Location:** /Users/milfred/.openclaw/agents/hawk/
- **Role:** Reviews all code from Claude before deployment
- **Used by:** Alex (you) to ensure code quality
- **Integration:** Dashboard + GitHub (planned)

### Purpose
- Reviews Claude's code
- Catches bugs before production
- Enforces best practices
- Provides constructive feedback

### Review Criteria
- Code functionality
- Bug detection
- Security checks
- Performance optimization
- Code readability

### Workflow
1. Claude completes code → submits to Hawk
2. Hawk reviews (target: <5 min)
3. Approve → Deploy
4. Reject → Feedback to Claude → Fix → Re-review
