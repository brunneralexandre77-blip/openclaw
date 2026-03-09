import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { ArrowLeft, Play, Square, FileText, Clock, CheckCircle2, XCircle } from 'lucide-react'
import { useStore } from '../../store'
import { tasksApi } from '../../api'
import { useSocket } from '../../hooks/useSocket'

export function TaskDetail() {
  const { taskId } = useParams<{ taskId: string }>()
  const navigate = useNavigate()
  const { currentTask, setCurrentTask, currentRun, setCurrentRun } = useStore()
  const [logs, setLogs] = useState<string[]>([])
  const [loading, setLoading] = useState(true)
  const [running, setRunning] = useState(false)
  const { socket, isConnected } = useSocket()

  useEffect(() => {
    if (taskId) {
      loadTask()
    }
  }, [taskId])

  useEffect(() => {
    if (!socket || !currentRun) return

    socket.emit('subscribe_task_run', currentRun.id)

    socket.on('task_log', (data: any) => {
      if (data.runId === currentRun.id) {
        setLogs(prev => [...prev, data.data])
      }
    })

    socket.on('task_status_change', (data: any) => {
      if (data.runId === currentRun.id) {
        setCurrentRun({ ...currentRun, status: data.status, exitCode: data.exitCode })
        setRunning(data.status === 'running')
      }
    })

    return () => {
      socket.off('task_log')
      socket.off('task_status_change')
    }
  }, [socket, currentRun])

  const loadTask = async () => {
    setLoading(true)
    try {
      const data = await tasksApi.get(taskId!)
      setCurrentTask(data)
      
      // Load recent runs
      const runs = await tasksApi.getRuns(taskId!)
      if (runs.length > 0) {
        setCurrentRun(runs[0])
        
        // Load logs for current run
        const logData = await tasksApi.getLogs(runs[0].id)
        setLogs(logData.logs || [])
      }
    } catch (error) {
      console.error('Failed to load task:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleRun = async () => {
    setRunning(true)
    setLogs([])
    try {
      const result = await tasksApi.run(taskId!)
      console.log('Task started:', result)
    } catch (error) {
      console.error('Failed to run task:', error)
      setRunning(false)
    }
  }

  const handleCancel = async () => {
    if (!currentRun) return
    try {
      // Cancel API call would go here
      console.log('Canceling run:', currentRun.id)
    } catch (error) {
      console.error('Failed to cancel:', error)
    }
  }

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-gray-400">Loading task...</div>
      </div>
    )
  }

  if (!currentTask) {
    return (
      <div className="text-center py-16">
        <p className="text-gray-400">Task not found</p>
        <button onClick={() => navigate(-1)} className="btn-primary mt-4">
          Go Back
        </button>
      </div>
    )
  }

  const statusIcons: Record<string, any> = {
    'running': Clock,
    'completed': CheckCircle2,
    'failed': XCircle,
  }

  const StatusIcon = currentRun ? statusIcons[currentRun.status] : FileText

  return (
    <div className="space-y-6">
      {/* Breadcrumb */}
      <button 
        onClick={() => navigate(-1)}
        className="flex items-center text-gray-400 hover:text-white transition-colors"
      >
        <ArrowLeft className="w-4 h-4 mr-1" />
        Back
      </button>

      {/* Header */}
      <div className="flex items-start justify-between">
        <div>
          <div className="flex items-center space-x-3 mb-2">
            <h1 className="text-2xl font-bold text-white">{currentTask.title}</h1>
            <span className={`badge badge-${currentTask.priority === 'urgent' ? 'red' : currentTask.priority === 'high' ? 'amber' : 'gray'}`}>
              {currentTask.priority}
            </span>
          </div>
          <p className="text-gray-400">{currentTask.description || 'No description'}</p>
        </div>

        <div className="flex items-center space-x-2">
          {running ? (
            <button 
              onClick={handleCancel}
              className="btn-secondary text-accent-red border-accent-red hover:bg-accent-red/10 flex items-center"
            >
              <Square className="w-4 h-4 mr-2" />
              Cancel
            </button>
          ) : (
            <button 
              onClick={handleRun}
              className="btn-primary flex items-center"
            >
              <Play className="w-4 h-4 mr-2" />
              Run Task
            </button>
          )}
        </div>
      </div>

      {/* Status */}
      {currentRun && (
        <div className="card">
          <div className="flex items-center justify-between mb-4">
            <div className="flex items-center space-x-3">
              <StatusIcon className={`w-5 h-5 ${
                currentRun.status === 'completed' ? 'text-accent-green' :
                currentRun.status === 'failed' ? 'text-accent-red' :
                currentRun.status === 'running' ? 'text-accent-purple' :
                'text-gray-400'
              }`} />
              <div>
                <p className="font-medium text-white">
                  Run #{currentRun.id.slice(0, 8)}
                </p>
                <p className="text-sm text-gray-400">
                  {currentRun.status} {currentRun.exitCode !== null && `(exit ${currentRun.exitCode})`}
                </p>
              </div>
            </div>
            <div className="text-sm text-gray-500">
              {currentRun.startedAt && new Date(currentRun.startedAt).toLocaleString()}
            </div>
          </div>

          {/* Logs */}
          <div className="log-viewer h-96 font-mono text-sm">
            {logs.length === 0 ? (
              <div className="text-gray-500 italic">No logs yet...</div>
            ) : (
              logs.map((log, i) => (
                <div key={i} className="log-line">
                  <span className="text-gray-500">[{new Date().toLocaleTimeString()}]</span>{' '}
                  <span className="log-stdout">{log}</span>
                </div>
              ))
            )}
            {running && (
              <div className="animate-pulse text-accent-cyan">Running...</div>
            )}
          </div>
        </div>
      )}

      {/* Task Details */}
      <div className="card">
        <h3 className="font-semibold text-white mb-4">Details</h3>
        <div className="grid grid-cols-2 gap-4 text-sm">
          <div>
            <p className="text-gray-500">Type</p>
            <p className="text-white capitalize">{currentTask.type}</p>
          </div>
          <div>
            <p className="text-gray-500">Status</p>
            <p className="text-white capitalize">{currentTask.status.replace('-', ' ')}</p>
          </div>
          <div>
            <p className="text-gray-500">Priority</p>
            <p className="text-white capitalize">{currentTask.priority}</p>
          </div>
          {currentTask.dueDate && (
            <div>
              <p className="text-gray-500">Due Date</p>
              <p className="text-white">{new Date(currentTask.dueDate).toLocaleDateString()}</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
