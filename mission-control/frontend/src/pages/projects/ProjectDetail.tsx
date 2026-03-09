import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { FolderKanban, GitBranch, Clock, ArrowLeft, Edit2, Trash2 } from 'lucide-react'
import { useStore } from '../../store'
import { projectsApi } from '../../api'
import { CreateProjectModal } from './CreateProjectModal'

export function ProjectDetail() {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const { currentProject, setCurrentProject, removeProject } = useStore()
  const [loading, setLoading] = useState(true)
  const [showEditModal, setShowEditModal] = useState(false)

  useEffect(() => {
    if (id) {
      loadProject()
    }
  }, [id])

  const loadProject = async () => {
    setLoading(true)
    try {
      const data = await projectsApi.get(id!)
      setCurrentProject(data)
    } catch (error) {
      console.error('Failed to load project:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleDelete = async () => {
    if (!confirm('Are you sure you want to delete this project?')) return
    
    try {
      await projectsApi.delete(id!)
      removeProject(id!)
      navigate('/projects')
    } catch (error) {
      console.error('Failed to delete project:', error)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-gray-400">Loading project...</div>
      </div>
    )
  }

  if (!currentProject) {
    return (
      <div className="text-center py-16">
        <p className="text-gray-400">Project not found</p>
        <button onClick={() => navigate('/projects')} className="btn-primary mt-4">
          Back to Projects
        </button>
      </div>
    )
  }

  return (
    <div className="space-y-6">
      {/* Breadcrumb */}
      <button 
        onClick={() => navigate('/projects')}
        className="flex items-center text-gray-400 hover:text-white transition-colors"
      >
        <ArrowLeft className="w-4 h-4 mr-1" />
        Back to Projects
      </button>

      {/* Header */}
      <div className="flex items-start justify-between">
        <div className="flex items-start space-x-4">
          <div className="p-3 bg-accent-cyan/10 rounded-xl">
            <FolderKanban className="w-8 h-8 text-accent-cyan" />
          </div>
          <div>
            <h1 className="text-2xl font-bold text-white">{currentProject.name}</h1>
            <p className="text-gray-400 mt-1">{currentProject.description || 'No description'}</p>
            
            <div className="flex items-center space-x-4 mt-3 text-sm text-gray-500">
              {currentProject.gitUrl && (
                <a 
                  href={currentProject.gitUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="flex items-center hover:text-accent-cyan transition-colors"
                >
                  <GitBranch className="w-4 h-4 mr-1" />
                  Repository
                </a>
              )}
              <span className="flex items-center">
                <Clock className="w-4 h-4 mr-1" />
                {currentProject.operationsCadence || 'Weekly'} cadence
              </span>
            </div>
          </div>
        </div>

        <div className="flex items-center space-x-2">
          <button 
            onClick={() => setShowEditModal(true)}
            className="btn-secondary flex items-center"
          >
            <Edit2 className="w-4 h-4 mr-2" />
            Edit
          </button>
          <button 
            onClick={handleDelete}
            className="btn-ghost text-accent-red hover:text-accent-red flex items-center"
          >
            <Trash2 className="w-4 h-4 mr-2" />
            Delete
          </button>
        </div>
      </div>

      {/* Quick Stats */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="card">
          <p className="text-gray-400 text-sm">Total Tasks</p>
          <p className="text-2xl font-bold text-white mt-1">
            {currentProject.stats?.total || 0}
          </p>
        </div>
        <div className="card">
          <p className="text-gray-400 text-sm">In Progress</p>
          <p className="text-2xl font-bold text-accent-purple mt-1">
            {currentProject.stats?.byStatus?.['in-progress'] || 0}
          </p>
        </div>
        <div className="card">
          <p className="text-gray-400 text-sm">Completed</p>
          <p className="text-2xl font-bold text-accent-green mt-1">
            {currentProject.stats?.byStatus?.['done'] || 0}
          </p>
        </div>
        <div className="card">
          <p className="text-gray-400 text-sm">Blocked</p>
          <p className="text-2xl font-bold text-accent-red mt-1">
            {currentProject.stats?.byStatus?.['blocked'] || 0}
          </p>
        </div>
      </div>

      {/* Navigation Tabs */}
      <div className="border-b border-border-subtle">
        <div className="flex space-x-1">
          <TabButton active onClick={() => {}}>
            Overview
          </TabButton>
          <TabButton onClick={() => navigate(`/projects/${id}/tasks`)}>
            Tasks
          </TabButton>
          <TabButton onClick={() => {}}>
            Files
          </TabButton>
          <TabButton onClick={() => {}}>
            Chat
          </TabButton>
          <TabButton onClick={() => {}}>
            Settings
          </TabButton>
        </div>
      </div>

      {/* Content */}
      <div className="card">
        <h3 className="font-semibold text-white mb-4">Recent Tasks</h3>
        {currentProject.recentTasks?.length === 0 ? (
          <p className="text-gray-500">No tasks yet. Create your first task.</p>
        ) : (
          <div className="space-y-2">
            {currentProject.recentTasks?.map((task: any) => (
              <div 
                key={task.id}
                onClick={() => navigate(`/tasks/${task.id}`)}
                className="flex items-center justify-between p-3 bg-background-tertiary rounded-lg hover:bg-white/5 cursor-pointer"
              >
                <span className="text-white">{task.title}</span>
                <span className={`badge badge-${task.status === 'done' ? 'green' : task.status === 'in-progress' ? 'purple' : 'gray'}`}>
                  {task.status}
                </span>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Edit Modal */}
      {showEditModal && (
        <CreateProjectModal
          project={currentProject}
          onClose={() => setShowEditModal(false)}
          onSuccess={() => {
            loadProject()
            setShowEditModal(false)
          }}
        />
      )}
    </div>
  )
}

function TabButton({ 
  children, 
  active, 
  onClick 
}: { 
  children: React.ReactNode
  active?: boolean
  onClick: () => void
}) {
  return (
    <button
      onClick={onClick}
      className={`px-4 py-2 text-sm font-medium border-b-2 transition-colors ${
        active
          ? 'text-accent-cyan border-accent-cyan'
          : 'text-gray-400 border-transparent hover:text-white'
      }`}
    >
      {children}
    </button>
  )
}
