import { Routes, Route } from 'react-router-dom'
import { Layout } from './components/Layout'
import { Dashboard } from './pages/Dashboard'
import { ProjectsList } from './pages/ProjectsList'
import { ProjectDetail } from './pages/ProjectDetail'
import { IssueDetail } from './pages/IssueDetail'
import { Executions } from './pages/Executions'
import { Files } from './pages/Files'
import { Settings } from './pages/Settings'

function App() {
  return (
    <Layout>
      <Routes>
        <Route path="/" element={<Dashboard />} />
        <Route path="/projects" element={<ProjectsList />} />
        <Route path="/projects/:id" element={<ProjectDetail />} />
        <Route path="/issues/:issueId" element={<IssueDetail />} />
        <Route path="/executions" element={<Executions />} />
        <Route path="/files" element={<Files />} />
        <Route path="/settings" element={<Settings />} />
      </Routes>
    </Layout>
  )
}

export default App
