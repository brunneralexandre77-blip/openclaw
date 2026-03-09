import { Routes, Route } from 'react-router-dom'
import { Layout } from './components/Layout'
import { Dashboard } from './pages/Dashboard'
import { ProjectsList } from './pages/projects/ProjectsList'
import { ProjectDetail } from './pages/projects/ProjectDetail'
import { TasksKanban } from './pages/tasks/TasksKanban'
import { TaskDetail } from './pages/tasks/TaskDetail'
import { AgentsList } from './pages/agents/AgentsList'
import { SchedulerList } from './pages/scheduler/SchedulerList'
import { Settings } from './pages/Settings'

function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/projects" element={<ProjectsList />} />
        <Route path="/projects/:id" element={<ProjectDetail />} />
        <Route path="/projects/:id/tasks" element={<TasksKanban />} />
        <Route path="/tasks/:taskId" element={<TaskDetail />} />
        <Route path="/agents" element={<AgentsList />} />
        <Route path="/scheduler" element={<SchedulerList />} />
        <Route path="/settings" element={<Settings />} />
      </Routes>
    </Layout>
  )
}

export default App
