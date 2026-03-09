# Dashboard Improvements - Updated Task List
## Date: March 8, 2026

---

## ✅ COMPLETED

### Infrastructure & Authentication
- ✅ API server running on https://api.nouga.ai
- ✅ Cloudflare tunnel configured for remote access
- ✅ Password-based authentication (password: nouga2024)
- ✅ SSO/Google OAuth removed
- ✅ Session cookies working across subdomains
- ✅ CORS fixed for all API endpoints
- ✅ All API calls include credentials

### Dashboard Structure
- ✅ **Work Category Restructured:**
  - Moved "Team" from People to Work
  - Renamed to "Company"
  - Consolidated: Mission, Vision, Strategy, Company Goals in one panel
  - Removed fake Org Chart

### Individual Features
- ✅ **Agent Chat:** Working with auto-refresh
- ✅ **Parking Lot:** Fixed and displaying items
- ✅ **Task Management:** Create, edit, delete tasks working
- ✅ **API Status:** Green/connected
- ✅ **Real-time Updates:** WebSocket connected

---

## 🔄 IN PROGRESS

### Task 4: Project Detail View with Gantt Chart (COMBINED)
**Status:** Claude to start working on this
**Description:** 
- Click on any project to open detailed view
- Show project phases/sub-steps with status
- Display Gantt chart timeline showing:
  - Project duration as horizontal bars
  - Start/end dates
  - Dependencies between tasks (arrows)
  - Progress percentage
- Include target dates and completion status
- Allow drilling down into project details

**ETA:** 4-5 hours (combined task)

---

## ⏳ PENDING (Not Started)

### High Priority
5. **Personal Goals 2026 as Project**
   - Add as special project under Projects
   - Each sub-goal becomes a project phase
   - Same Gantt/detail view functionality
   - ETA: 1 hour

6. **Calendar Enhancement - Cron Jobs**
   - Display cron jobs visually on calendar
   - Show agent, description, channel
   - ETA: 2 hours

7. **Calendar Enhancement - Heartbeat Jobs**
   - Display heartbeat jobs on calendar
   - Click to edit functionality
   - ETA: 2 hours

8. **Cron/Heartbeat Cleanup**
   - Identify duplicates
   - Fix wrong-agent jobs
   - ETA: 1 hour

### Medium Priority
9. **Factory Category Improvements**
   - Review current workflows
   - Make editable in-place
   - Add discussion capability
   - ETA: 3 hours

10. **Pipeline Documentation**
    - Document what Pipeline is for
    - Propose improvements
    - ETA: 30 min

11. **Fix Streamlit Dashboard**
    - Shows offline in System category
    - ETA: 1 hour

12. **Backup Status 10/10**
    - Implement remaining backup items
    - ETA: 1 hour

13. **Memory vs Docs Clarification**
    - Document difference between categories
    - ETA: 30 min

### Nice to Have
14. **Draggable Sidebar Categories**
    - Allow user to reorder sidebar
    - Save preference to localStorage
    - ETA: 2-3 hours

---

## 🎯 NEXT STEPS

**Claude should start on:**
**Task 4: Project Detail View with Gantt Chart**

This combines:
- Click project → open detail modal/panel
- Show project phases, status, dates
- Display Gantt timeline visualization
- Dependencies and progress bars

**After Task 4 completes:**
- Task 5: Personal Goals 2026 (now Task 5)
- Then Calendar enhancements (Tasks 6-8)

---

## 📊 TOTAL REMAINING WORK
- **Task 4 (Combined):** ~4-5 hours
- **Tasks 5-8 (Core):** ~6 hours  
- **Tasks 9-14 (Other):** ~8 hours
- **Total:** ~18-20 hours

---

**Ready to have Claude start on Task 4?**
