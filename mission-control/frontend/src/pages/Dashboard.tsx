import { useEffect } from 'react'
import { useNavigate } from 'react-router-dom'
import { FolderKanban, CheckCircle2, Clock, AlertCircle, Play } from 'lucide-react'
import { useStore } from '../store'
import { projectsApi, tasksApi } from '../api'

export function Dashboard() {
  const navigate = useNavigate()
  const { 
    projects, 
    tasks, 
    setProjects, 
    setTasks,
    loading, 
    setLoading 
  } = useStore()

  useEffect(() => {
    loadData()
  }, [])

  const loadData = async () => {
    setLoading('dashboard', true)
    try {
      const [projectsData, tasksData] = await Promise.all([
        projectsApi.list(),
        tasksApi.list(),
      ])
      setProjects(projectsData)
      setTasks(tasksData)
    } catch (error) {
      console.error('Failed to load dashboard data:', error)
    } finally {
      setLoading('dashboard', false)
    }
  }

  const activeProjects = projects.filter(p => p.stats && p.stats.total > 0).length
  const inProgressTasks = tasks.filter(t => t.status === 'in-progress').length
  const completedTasks = tasks.filter(t => t.status === 'done').length
  const blockedTasks = tasks.filter(t => t.status === 'blocked').length

  return (
    <div className="space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-2xl font-bold text-white">Dashboard</h1>
        <p className="text-gray-400 mt-1">Overview of all your projects and tasks</p>
      </div>

      {/* Stats */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        <StatCard
          title="Active Projects"
          value={activeProjects}
          icon={FolderKanban}
          color="cyan"
          onClick={() => navigate('/projects')}
        />
        <StatCard
          title="In Progress"
          value={inProgressTasks}
          icon={Play}
          color="purple"
          onClick={() => navigate('/projects')}
        />
        <StatCard
          title="Completed"
          value={completedTasks}
          icon={CheckCircle2}
          color="green"
          onClick={() => navigate('/projects')}
        />
        <StatCard
          title="Blocked"
          value={blockedTasks}
          icon={AlertCircle}
          color="red"
          onClick={() => navigate('/projects')}
        />
      </div>

      {/* Recent Projects */}
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-lg font-semibold">Recent Projects</h2>
          <button 
            onClick={() => navigate('/projects')}
            className="text-accent-cyan hover:text-accent-cyan/80 text-sm"
          >
            View all
          </button>
        </div>
        
        {projects.length === 0 ? (
          <div className="text-center py-8 text-gray-500">
            <FolderKanban className="w-12 h-12 mx-auto mb-3 opacity-50" />
            <p>No projects yet. Create your first project to get started.</p>
            <button 
              onClick={() => navigate('/projects')}
              className="btn-primary mt-4"
            >
              Create Project
            </button>
          </div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {projects.slice(0, 6).map((project) => (
              <div
                key={project.id}
                onClick={() => navigate(`/projects/${project.id}`)}
                className="card card-hover cursor-pointer"
              >
                <h3 className="font-medium text-white truncate">{project.name}</h3>
                <p className="text-sm text-gray-400 mt-1 line-clamp-2">
                  {project.description || 'No description'}
                </p>
                <div className="flex items-center justify-between mt-4 text-xs text-gray-500">
                  <span>{project.stats?.total || 0} tasks</span>
                  <span>{new Date(project.updatedAt).toLocaleDateString()}</span>
                </div>
              </div>
            ))}
          </div>
        )}
      </div>

      {/* Recent Tasks */}
      <div className="card">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-lg font-semibold">Recent Tasks</h2>
        </div>
        
        {tasks.length === 0 ? (
          <div className="text-center py-8 text-gray-500">
            <Clock className="w-12 h-12 mx-auto mb-3 opacity-50" />
            <p>No tasks yet. Create tasks within projects.</p>
          </div>
        ) : (
          <div className="space-y-2">
            {tasks.slice(0, 5).map((task) => (
              <div
                key={task.id}
                onClick={() => navigate(`/tasks/${task.id}`)}
                className="flex items-center justify-between p-3 bg-background-tertiary rounded-lg hover:bg-white/5 cursor-pointer transition-colors"
              >
                <div className="flex items-center space-x-3">
                  <StatusBadge status={task.status} />
                  <span className="text-white">{task.title}</span>
                </div>
                <PriorityBadge priority={task.priority} />
              </div>
            ))}
          </div>
        )}
      </div>
    </div>
  )
}

function StatCard({ 
  title, 
  value, 
  icon: Icon, 
  color,
  onClick 
}: { 
  title: string
  value: number
  icon: any
  color: 'cyan' | 'purple' | 'green' | 'red'
  onClick: () => void
}) {
  const colorClasses = {
    cyan: 'bg-accent-cyan/20 text-accent-cyan',
    purple: 'bg-accent-purple/20 text-accent-purple',
    green: 'bg-accent-green/20 text-accent-green',
    red: 'bg-accent-red/20 text-accent-red',
  }

  return (
    <div 
      onClick={onClick}
      className="card card-hover cursor-pointer"
    >
      <div className="flex items-center justify-between">
        <div>
          <p className="text-gray-400 text-sm">{title}</p>
          <p className="text-3xl font-bold text-white mt-1">{value}</p>
        </div>
        <div className={`p-3 rounded-lg ${colorClasses[color]}`}>
          <Icon className="w-6 h-6" />
        </div>
      </div>
    </div>
  )
}

function StatusBadge({ status }: { status: string }) {
  const classes: Record<string, string> = {
    'backlog': 'badge-gray',
    'planned': 'badge-cyan',
    'in-progress': 'badge-purple',
    'blocked': 'badge-red',
    'done': 'badge-green',
  }
  
  return (
    <span className={`badge ${classes[status] || 'badge-gray'}`}>
      {status.replace('-', ' ')}
    </span>
  )
}

function PriorityBadge({ priority }: { priority: string }) {
  const classes: Record<string, string> = {
    'low': 'text-gray-400',
    'medium': 'text-accent-cyan',
    'high': 'text-accent-amber',
    'urgent': 'text-accent-red',
  }
  
  return (
    <span className={`text-xs font-medium ${classes[priority] || 'text-gray-400'}`}>
      {priority}
    </span>
  )
}
