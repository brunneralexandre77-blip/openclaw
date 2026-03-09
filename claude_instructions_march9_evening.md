# DETAILED INSTRUCTIONS FOR CLAUDE - MARCH 9, 2026 (EVENING)

## ISSUE #1: PROJECTS PANEL - Add Create/Delete Project Buttons

### Current State
- Projects panel shows list of projects
- Can click project to see tasks
- CANNOT create new project from landing page
- CANNOT delete project from landing page

### Required Implementation

#### A. Add "Create New Project" Button
**Location:** Top of Projects panel, next to header

**Button Design:**
- Position: Right side of "Projects" header
- Style: Primary button (blue), with + icon
- Text: "+ New Project"

**Click Action:**
1. Open modal dialog:
   ```
   ┌─────────────────────────────┐
   │ Create New Project          │
   ├─────────────────────────────┤
   │ Project Name:               │
   │ [____________________]      │
   │                             │
   │ Description:                │
   │ [____________________]      │
   │                             │
   │ [Cancel]  [Create Project]  │
   └─────────────────────────────┘
   ```

2. On Create:
   - POST to /api/projects
   - Body: { name, description, status: "active" }
   - Refresh projects list
   - Show success message

#### B. Add "Delete Project" Button
**Location:** Each project row, in Actions column

**Button Design:**
- Icon: 🗑️ or "Delete"
- Style: Danger/red, small button
- Position: Right side of project row

**Click Action:**
1. Confirm dialog:
   ```
   Delete Project "Project Name"?
   
   This will delete the project and all its tasks.
   This action cannot be undone.
   
   [Cancel]  [Delete]
   ```

2. On Confirm:
   - DELETE to /api/projects/{id}
   - Remove from list
   - Show success message
   - If currently viewing that project, return to projects list

#### C. API Endpoints (Verify/Create)
```javascript
// Create project
POST /api/projects
Body: { name: string, description: string, status: "active" }

// Delete project
DELETE /api/projects/{project_id}
```

### Acceptance Criteria
- [ ] "+ New Project" button visible on Projects panel
- [ ] Click opens create modal
- [ ] Can enter name and description
- [ ] Creates project successfully
- [ ] New project appears in list
- [ ] Delete button on each project row
- [ ] Confirm dialog before delete
- [ ] Deletes successfully
- [ ] List updates after delete

---

## ISSUE #2: AGENT HUB - Fix Loading Issues & Prioritization

### Current Problems
1. **Intermittent loading errors:** "Failed to load agent", "Network error"
2. **CORS/origin issues:** Page at nouga.ai, API restrictions
3. **Cache issues:** Content comes and goes
4. **No prioritization:** Tasks not ordered by priority level

### Required Implementation

#### A. Fix Loading/Network Errors

**Root Cause Analysis:**
The error suggests the Agent Hub is making requests that fail intermittently. Check:

1. **CORS Configuration:**
   - API must allow https://nouga.ai (not http)
   - Must allow credentials
   - Check: Access-Control-Allow-Origin header

2. **Request Origin:**
   - If page loaded as http://nouga.ai, requests may fail
   - Force HTTPS redirect or handle both

3. **Cache Issues:**
   - Add cache-busting to agent hub requests
   - Use timestamp or version in URL

**Fix Implementation:**
```javascript
// In agent hub fetch calls, add:
fetch(`/api/agents?_t=${Date.now()}`, {
  credentials: "include",
  headers: {
    "Cache-Control": "no-cache"
  }
})
```

**Also check:**
- Is the API endpoint /api/agents working?
- Are credentials (cookies) being sent?
- Is there a rate limit being hit?

#### B. Add Prioritization System

**Current:** Tasks shown in random/add order
**New:** Tasks ordered by priority (High → Medium → Low)

**Implementation:**

1. **Add Priority Field to Tasks:**
   - Field: priority ("high", "medium", "low")
   - Display: 🔴 High, 🟡 Medium, 🟢 Low
   - Editable: Dropdown in task row

2. **Sort by Priority:**
   ```javascript
   tasks.sort((a, b) => {
     const priorityOrder = { high: 0, medium: 1, low: 2 };
     return priorityOrder[a.priority] - priorityOrder[b.priority];
   });
   ```

3. **Visual Priority Indicator:**
   - Color-coded badge: 🔴 🟡 🟢
   - Show in task list
   - Show in agent task queue

4. **Priority Management:**
   - Click priority badge to change
   - Options: High, Medium, Low
   - Auto-reorder when changed

#### C. Agent Hub Layout Improvements

**Current Issues:**
- Loading errors
- No clear priority ordering
- Tasks not organized

**New Layout:**
```
┌─────────────────────────────────────────────────────────────┐
│ AGENT MANAGEMENT OVERVIEW                          [Refresh]│
├─────────────────────────────────────────────────────────────┤
│ 🤖 Claude                                    [Assign Task]  │
│ Status: 🟢 Active  |  Current: Task Name  |  Progress: 75% │
│                                                             │
│ Priority Queue:                                             │
│ 🔴 High    │ Fix timeline bars          │ [Start] [Edit]   │
│ 🟡 Medium  │ Add column resizing        │ [Start] [Edit]   │
│ 🟢 Low     │ Update documentation       │ [Start] [Edit]   │
└─────────────────────────────────────────────────────────────┘
```

### Acceptance Criteria
- [ ] Agent Hub loads without network errors
- [ ] No more "Failed to load agent" errors
- [ ] CORS issues resolved
- [ ] Cache issues fixed
- [ ] Tasks sorted by priority (High first)
- [ ] Priority badges visible
- [ ] Can change priority (reorders automatically)

---

## ISSUE #3: AGENT WORKFLOW - Keep All Agents Busy (No Downtime)

### Current Problem
- Agents finish tasks and become idle
- No automatic assignment of next task
- Manual intervention required to keep agents productive

### Required Implementation: Automatic Task Queue System

#### A. Task Queue Per Agent

**Each agent has:**
- Current task (what they're working on now)
- Task queue (ordered list of upcoming tasks)
- Status: Active / Idle / Paused

**Data Structure:**
```javascript
const agent = {
  id: "claude",
  name: "Claude",
  status: "active", // active, idle, paused
  currentTask: { id: 1, title: "Fix timeline", priority: "high" },
  queue: [
    { id: 2, title: "Add resizing", priority: "medium" },
    { id: 3, title: "Update docs", priority: "low" }
  ]
};
```

#### B. Automatic Task Assignment

**When agent finishes current task:**
1. Mark current task as "done"
2. Automatically pick next task from queue (highest priority first)
3. Set as current task
4. Start work immediately
5. Notify user (optional: sound or visual notification)

**Implementation:**
```javascript
function onTaskComplete(agentId) {
  const agent = getAgent(agentId);
  
  // Mark current as done
  completeTask(agent.currentTask.id);
  
  // Get next task from queue
  const nextTask = agent.queue
    .sort((a, b) => priorityOrder[a.priority] - priorityOrder[b.priority])
    .find(t => t.status === "pending");
  
  if (nextTask) {
    // Auto-assign next task
    agent.currentTask = nextTask;
    nextTask.status = "active";
    startTask(nextTask);
    
    // Notify
    notifyUser(`${agent.name} started: ${nextTask.title}`);
  } else {
    // No more tasks
    agent.status = "idle";
    notifyUser(`${agent.name} is idle - add more tasks`);
  }
}
```

#### C. Smart Task Distribution

**When new task created:**
1. Analyze all agents:
   - Current workload (how many tasks in queue)
   - Availability (active vs idle)
   - Specialization (which agent is best for this task)

2. Auto-assign to optimal agent:
   - Priority 1: Idle agent with relevant skills
   - Priority 2: Active agent with shortest queue
   - Priority 3: Any available agent

3. Notify user of assignment

**Implementation:**
```javascript
function autoAssignTask(task) {
  const agents = getAllAgents();
  
  // Find best agent
  const bestAgent = agents
    .filter(a => a.status !== "paused")
    .sort((a, b) => {
      // Idle agents first
      if (a.status === "idle" && b.status !== "idle") return -1;
      if (b.status === "idle" && a.status !== "idle") return 1;
      
      // Then by queue length
      return a.queue.length - b.queue.length;
    })[0];
  
  if (bestAgent) {
    assignTaskToAgent(task, bestAgent.id);
    notifyUser(`Auto-assigned "${task.title}" to ${bestAgent.name}`);
  }
}
```

#### D. User Controls

**Override Auto-Assignment:**
- User can manually assign task to specific agent
- User can reorder task queue (drag and drop)
- User can pause agent (prevents auto-assignment)

**Settings:**
- [ ] Enable auto-assignment (default: on)
- [ ] Enable auto-start next task (default: on)
- [ ] Notify on task completion (default: on)
- [ ] Notify on idle agent (default: on)

#### E. Visual Indicators

**Agent Status:**
- 🟢 Active + has queue: "Working on X, Y more queued"
- 🟡 Idle + has queue: "Ready - X tasks waiting"
- 🟡 Idle + no queue: "Idle - add tasks"
- 🔴 Paused: "Paused by user"

**Dashboard Widget:**
```
┌─────────────────────────────────────┐
│ Agent Status Summary                │
├─────────────────────────────────────┤
│ Active: 4 agents working            │
│ Idle: 2 agents ready                │
│ Total tasks queued: 12              │
│                                     │
│ [Auto-Assign New Tasks: ON]         │
└─────────────────────────────────────┘
```

### Acceptance Criteria
- [ ] Each agent has task queue
- [ ] Tasks auto-assigned when created
- [ ] Next task auto-starts when current completes
- [ ] No agent sits idle if tasks available
- [ ] User can override auto-assignment
- [ ] Visual status shows agent workload
- [ ] Notifications on completion/idle

---

## IMPLEMENTATION ORDER

### Phase 1: Projects Panel (Quick Win)
1. Add "Create Project" button
2. Add "Delete Project" button
3. Test both functions

### Phase 2: Agent Hub Fixes
1. Fix network/CORS errors
2. Add priority field to tasks
3. Sort tasks by priority
4. Test loading stability

### Phase 3: Agent Workflow Automation
1. Create task queue system
2. Implement auto-assignment
3. Implement auto-start next task
4. Add user controls and settings
5. Test full workflow

---

## TESTING CHECKLIST

For each fix:
- [ ] Feature implemented
- [ ] Tested in browser
- [ ] Edge cases handled
- [ ] No console errors
- [ ] User experience smooth

Report back after each phase.
