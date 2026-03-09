import { useEffect, useState } from 'react'
import { Calendar, Plus, Play, Pause, Trash2, Clock } from 'lucide-react'
import { useStore } from '../../store'
import { schedulerApi } from '../../api'

export function SchedulerList() {
  const { schedulerJobs, setSchedulerJobs } = useStore()
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    loadJobs()
  }, [])

  const loadJobs = async () => {
    setLoading(true)
    try {
      const data = await schedulerApi.list()
      setSchedulerJobs(data)
    } catch (error) {
      console.error('Failed to load jobs:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleToggle = async (id: string) => {
    try {
      await schedulerApi.toggle(id)
      loadJobs()
    } catch (error) {
      console.error('Failed to toggle job:', error)
    }
  }

  const handleRunNow = async (id: string) => {
    try {
      await schedulerApi.runNow(id)
    } catch (error) {
      console.error('Failed to run job:', error)
    }
  }

  const handleDelete = async (id: string) => {
    if (!confirm('Are you sure?')) return
    try {
      await schedulerApi.delete(id)
      loadJobs()
    } catch (error) {
      console.error('Failed to delete job:', error)
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">Scheduler</h1>
          <p className="text-gray-400 mt-1">Manage recurring tasks</p>
        </div>
        <button className="btn-primary flex items-center">
          <Plus className="w-4 h-4 mr-2" />
          New Job
        </button>
      </div>

      {schedulerJobs.length === 0 ? (
        <div className="card text-center py-16">
          <Calendar className="w-16 h-16 mx-auto mb-4 text-gray-600" />
          <h3 className="text-lg font-medium text-white mb-2">No scheduled jobs</h3>
          <p className="text-gray-400">Create your first scheduled job</p>
        </div>
      ) : (
        <div className="space-y-4">
          {schedulerJobs.map((job) => (
            <div key={job.id} className="card flex items-center justify-between">
              <div className="flex items-center space-x-4">
                <div className="p-2 bg-accent-cyan/10 rounded-lg">
                  <Clock className="w-5 h-5 text-accent-cyan" />
                </div>
                <div>
                  <h3 className="font-medium text-white">{job.name}</h3>
                  <p className="text-sm text-gray-400">
                    {job.cronExpression} • {job.jobType}
                  </p>
                </div>
              </div>
              
              <div className="flex items-center space-x-2">
                <button 
                  onClick={() => handleRunNow(job.id)}
                  className="p-2 hover:bg-white/5 rounded-lg text-gray-400 hover:text-white"
                  title="Run now"
                >
                  <Play className="w-4 h-4" />
                </button>
                <button 
                  onClick={() => handleToggle(job.id)}
                  className="p-2 hover:bg-white/5 rounded-lg text-gray-400 hover:text-white"
                  title={job.enabled ? 'Pause' : 'Enable'}
                >
                  {job.enabled ? <Pause className="w-4 h-4" /> : <Play className="w-4 h-4" />}
                </button>
                <button 
                  onClick={() => handleDelete(job.id)}
                  className="p-2 hover:bg-white/5 rounded-lg text-gray-400 hover:text-accent-red"
                  title="Delete"
                >
                  <Trash2 className="w-4 h-4" />
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
