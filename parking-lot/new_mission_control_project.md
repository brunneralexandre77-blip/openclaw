# MAJOR PROJECT: OpenClaw Web UI Control Center
**Phase:** 1 - Assessment & Design  
**Type:** Full-stack engineering + product design  
**Date:** February 23, 2026  
**Status:** Logged for later assessment  
**Priority:** HIGH (infrastructure)  
**Timeline:** Multi-week project  

---

## Executive Summary

Build a polished, local-hosted "mission control" dashboard for managing all OpenClaw projects, tasks, sub-agents, automations, and outputs in one place.

**This is NOT replacing the existing OpenClaw Web UI** - it's an optional second dashboard focused on operating multiple projects at once.

---

## Goals & Outcomes

### Primary Goals:
1. ✅ One dashboard to view all projects and status at a glance
2. ✅ Create and manage projects, tasks, and sub-agents with workflows
3. ✅ Track active, queued, and completed tasks with logs/artifacts
4. ✅ Built-in web chat with OpenClaw agents (per project context)
5. ✅ Cron/scheduler area (view, create, edit, run, enable/disable)
6. ✅ File/output management (browse, search, open in OS)
7. ✅ Clean UI, fast, reliable, operational feel

### Target User:
- **Primary:** Alex (operator)
- **Secondary:** Small internal team
- **Needs:** Quick visibility, fast triage, clear next actions

---

## Key Context & Constraints

### Must Have:
- ✅ Local-first (LAN only by default)
- ✅ Mac/Linux first, VPS optional later
- ✅ Strict project separation
- ✅ Integrate with OpenClaw config (~/.openclaw/openclaw.json)
- ✅ Link to filesystem outputs
- ✅ Fast, reliable, operational feel

### Must NOT Have:
- ❌ Replace OpenClaw's entire UI
- ❌ Cloud dependencies (offline friendly)
- ❌ Heavy enterprise auth
- ❌ Complex external integrations

---

## Technology Stack

| Layer | Technology |
|-------|-----------|
| **Frontend** | React + TypeScript + Tailwind CSS |
| **Backend** | Node.js (Express or Fastify) + TypeScript |
| **Database** | SQLite (via Prisma or Drizzle) |
| **Real-time** | WebSocket (task updates, chat streaming) |
| **Packaging** | Docker Compose (optional) + npm scripts |
| **OS Integration** | Shell commands for "Open in Finder" |

---

## Core Features

### A) Projects Module
**Project Creation Wizard:**
- Name, description, tags
- Project root directory path
- Output directory path
- Default agent or agent group (from openclaw.json)
- Optional Git repo link (metadata)
- Operations cadence (daily, weekly)

**Project Detail Page:**
- **Overview:** status, last run, open tasks, next scheduled
- **Tasks Board:** Backlog → Planned → In Progress → Blocked → Done
- **Agents:** assigned agents, notes, quick actions
- **Files:** output folders, artifacts, recent files
- **Activity Timeline:** task events, scheduler runs, chat summaries

### B) Tasks Module
**Task Types:**
1. **Plan Task** - Research, PRD, roadmap
2. **Build Task** - Feature build, bug fix, implementation
3. **Ops Task** - Monitoring, outreach, reporting, maintenance

**Task Fields:**
- Title, description, type
- Priority, status, due date
- Assigned agent(s)
- Estimated/actual time
- Output artifacts
- Related files/links

### C) Agents Module
- View all available agents (from openclaw.json)
- Agent status and health
- Quick actions per agent
- Agent-specific output folders
- Agent logs and history

### D) Scheduler Module
- View all cron jobs
- Create new scheduled tasks
- Edit existing schedules
- Run now (manual trigger)
- Enable/disable jobs
- View execution history

### E) Chat Module
- Web chat interface
- Context-aware (per project)
- Connect to OpenClaw agent
- Message history
- File attachments

### F) File Management
- Browse output folders
- View artifacts
- Search across files
- Open in OS file explorer
- Quick preview

---

## Integration Requirements

### OpenClaw Config:
```
~/.openclaw/openclaw.json (read-only)
```
- Detect available agents
- Read agent configurations
- Map to dashboard

### Per-Project Mapping:
- Which agent(s) used
- Working directory root
- Output folder root
- Environment variables (encrypted storage)
- Secrets references (not plain text)

### Task Tracking:
- Show running tasks
- Show completed tasks
- Link to output artifacts
- Execution logs

---

## Phase 1: Assessment & Design

### Deliverables:
1. **Technical Architecture Document**
   - System design
   - Data flow
   - API design
   - Security model

2. **UI/UX Wireframes & Designs**
   - Dashboard layout
   - Project view
   - Task board
   - Chat interface
   - Mobile-responsive

3. **Database Schema**
   - Entity relationships
   - Table definitions
   - Migration strategy

4. **API Specification**
   - REST endpoints
   - WebSocket events
   - Authentication (local)

5. **Development Roadmap**
   - Sprint planning
   - Feature prioritization
   - Timeline estimates

6. **Resource Requirements**
   - Development hours
   - Skills needed
   - Tools/licenses

7. **Risk Assessment**
   - Technical risks
   - Integration challenges
   - Mitigation strategies

### Phase 1 Duration:
**Estimated:** 20-30 hours over 1-2 weeks

---

## Phase 2+: Development

### Estimated Timeline:
- **Phase 2 (MVP):** Core features, 4-6 weeks
- **Phase 3 (Enhancement):** Advanced features, 3-4 weeks
- **Phase 4 (Polish):** UI/UX refinement, 2-3 weeks

**Total Development:** 9-13 weeks

---

## Success Metrics

| Metric | Target |
|--------|--------|
| Page load time | <2 seconds |
| Task creation time | <30 seconds |
| File open time | <1 second |
| WebSocket latency | <100ms |
| Uptime | 99.5% |
| User satisfaction | >90% |

---

## Comparison to Existing Systems

| Feature | Current Plane | New Control Center |
|---------|--------------|-------------------|
| **Scope** | Project management | Multi-project operations |
| **Integration** | Standalone | OpenClaw-native |
| **Agents** | Manual tracking | Auto-detected from config |
| **Files** | Links only | Integrated browsing |
| **Chat** | N/A | Built-in agent chat |
| **Scheduler** | External cron | Built-in scheduler UI |
| **Hosting** | Local Plane | Local (tighter integration) |

---

## Why Build This?

**Current Pain Points:**
- Plane doesn't know about OpenClaw agents
- File management is manual
- No integrated chat with agents
- No visual scheduler
- Context switching between tools

**This Solves:**
- Single dashboard for everything
- Automatic agent detection
- Integrated file management
- Built-in agent communication
- Visual task and schedule management

---

## Next Steps

### Decision Required:
1. **Priority:** Relative to other parking lot items?
2. **Timeline:** Start now or defer?
3. **Resources:** Dedicated time or incremental?
4. **Scope:** Full build or MVP first?

### If Approved for Phase 1:
1. Schedule assessment sessions (3-4 hours)
2. Create architecture document
3. Design UI/UX wireframes
4. Plan database schema
5. Estimate full development timeline

---

## Notes

**This is a significant infrastructure investment.**  
**Estimated total effort: 200-300 hours over 3 months.**  
**Recommendation: Phase 1 assessment first, then decide on full build.**

---

---

## DETAILED REQUIREMENTS (Complete Brief)

### B) Tasks Module (Detailed)

**Task Fields:**
- Title, description, type (Plan/Build/Ops)
- Priority, status, due date
- Project, assignee agent
- Dependencies (other tasks)
- Links: docs, URLs
- Output folder pointer
- Expected deliverables checklist

**Task Execution:**
- "Run task" button → triggers OpenClaw run via backend
- Store logs, timestamps, exit status
- Capture artifacts (scan output folder before/after, diff)

### C) Agents & Sub-Agents Module

**Agents Index Page:**
- Show all agents from ~/.openclaw/openclaw.json
- Show which projects use which agents
- Notes and capabilities fields (editable in Control Center DB)
- Per-project "agent loadout":
  - Primary agent
  - Sub-agents
- Quick "chat as agent" from project context

### D) Scheduler (Cron Jobs)

**Scheduler Page:**
- List jobs: name, project, schedule (cron), enabled, last run, next run
- Create job wizard:
  - Select project
  - Select job type: run task, run agent prompt, maintenance script
  - Cron expression builder + raw input
  - "Run now" button
- Execution log history per job

**Implementation:**
- Node scheduler (node-cron) always on
- Save schedules to SQLite, reload on startup
- Prevent overlapping runs (unless allowed)
- Timezone handling with clear UI display

### E) Web Chat (Per Project)

**Chat UI:**
- Inside each project
- Select agent
- Real-time message streaming
- Context badges: project, selected task, selected files
- "Send output to task notes"
- "Create task from chat"
- Minimal chat memory
- Store sessions in SQLite
- Searchable chat history
- Export chat to markdown in project output directory

### F) Files & Outputs

**Files Tab:**
- Show output directory tree
- Search filenames and text (small files)
- "Open folder" action
- "Copy path" action
- "Attach file to task"
- "Link file to task"

**Artifact Indexing:**
- Background indexing process (local)
- Updates recent files list and metadata
- Must NOT read secrets
- Must NOT scan outside configured directories

### G) Global Mission Control Dashboard

**Home Screen Widgets:**
- Active tasks across all projects
- Next scheduled runs
- Recent task completions
- Projects with blockers

**Quick Create:**
- Project
- Task
- Scheduler job

**Command Palette (Ctrl+K):**
- Jump to project
- Create task
- Run task
- Open output folder

---

## INTEGRATION DETAILS

### How to Run OpenClaw

**Adapter Layer - 2 Modes:**

**Mode 1: Stub Mode (early development)**
- Simulate task progress
- Write fake logs
- For UI testing without real OpenClaw

**Mode 2: Real OpenClaw Integration**
- Backend setting: OpenClaw CLI command + working directory
- Run child process
- Stream stdout/stderr to UI
- Save logs to disk and DB
- Per-project config: cwd, env vars, output folder

**Safety:**
- Validate paths against allowlisted project roots
- NO arbitrary shell commands from UI
- Only predefined templates and known OpenClaw commands
- "Admin settings" page for allowlist management

---

## SECURITY & PRIVACY

**Local Only (Default):**
- Bind backend to 127.0.0.1
- Optional basic auth toggle for LAN

**Secrets Management:**
- DO NOT store API keys in SQLite plain text
- Reference environment variables
- Settings page showing required env vars per project

---

## UX & DESIGN REQUIREMENTS

- Polished mission control style UI
- Fast navigation, minimal clutter
- Clear project separation
- Consistent components, good spacing, modern look
- Dark mode optional (preferred)

---

## DELIVERABLES REQUIRED FROM ME (Agent)

### Phase 1 Deliverables:

1. **✅ A PRODUCT SPEC** ← PRIMARY DELIVERABLE
   - Feature specifications
   - User flows
   - Technical requirements
   - Integration details

2. **Technical Architecture Document**
   - System architecture
   - Data flow diagrams
   - API specifications
   - Security model

3. **UI/UX Wireframes & Designs**
   - Dashboard layouts
   - Project views
   - Task boards
   - Chat interface
   - Mobile-responsive designs

4. **Database Schema**
   - Entity relationship diagram
   - Table definitions
   - Migration strategy

5. **Development Roadmap**
   - Sprint planning
   - Feature prioritization
   - Timeline estimates
   - Resource allocation

6. **Risk Assessment**
   - Technical risks
   - Integration challenges
   - Mitigation strategies

---

## NEXT STEPS

**To Start Phase 1:**
1. I create the Product Spec (deliverable #1)
2. Review with Alex
3. Iterate based on feedback
4. Proceed to architecture and design

**Ready to begin Phase 1 assessment when you approve!**

---

---

## 📜 PHILOSOPHICAL QUOTES FOR MISSION CONTROL UI

**Location:** Dashboard quotes/wisdom section  
**Purpose:** Motivational/philosophical reminders in the interface  
**Added:** February 23, 2026

### The Wisdom Collection:

1. **"The answers you seek are in the silence that you are avoiding"**
   - *On introspection and clarity*

2. **"Prioritizing the urgent at the cost of the important"**
   - *On strategic focus vs reactive work*

3. **"Perpetual sense of non-enoughness"**
   - *On recognizing abundance vs scarcity mindset*

4. **"Procrastination is the avoidance of discomfort"**
   - *On understanding resistance*

5. **"A lack of confidence kills more dreams than a lack of skills"**
   - *On belief vs capability*

6. **"Things are not bad enough to be bad and not good enough to be good"**
   - *On the limbo of indecision*

7. **"If you succeed at something you don't like, imagine how good you would be at something you love"**
   - *On alignment and passion*

8. **"Problems are a feature of life, not a bug"**
   - *On acceptance and resilience*

9. **"Fear lies in the vague, not in the precise"**
   - *On clarity dissolving anxiety*

10. **"Guaranteed failure versus having a shot at it"**
    - *On happiness and risk-taking*

### UI Implementation Ideas:
- Random quote on dashboard load
- Quote of the day widget
- Hover tooltip wisdom
- Loading screen philosophy
- Task completion celebrations with relevant quotes

---

*Major project - Full requirements documented*  
*Phase 1 ready to commence upon approval*
