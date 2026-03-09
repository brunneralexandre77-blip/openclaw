import { useEffect } from 'react'
import { Bot, RefreshCw } from 'lucide-react'
import { useStore } from '../../store'
import { agentsApi } from '../../api'

export function AgentsList() {
  const { agents, setAgents, loading, setLoading } = useStore()

  useEffect(() => {
    loadAgents()
  }, [])

  const loadAgents = async () => {
    setLoading('agents', true)
    try {
      const data = await agentsApi.list()
      setAgents(data)
    } catch (error) {
      console.error('Failed to load agents:', error)
    } finally {
      setLoading('agents', false)
    }
  }

  const handleSync = async () => {
    try {
      await agentsApi.sync()
      loadAgents()
    } catch (error) {
      console.error('Failed to sync agents:', error)
    }
  }

  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">Agents</h1>
          <p className="text-gray-400 mt-1">Manage OpenClaw agents</p>
        </div>
        <button 
          onClick={handleSync}
          className="btn-secondary flex items-center"
        >
          <RefreshCw className="w-4 h-4 mr-2" />
          Sync from OpenClaw
        </button>
      </div>

      {agents.length === 0 ? (
        <div className="card text-center py-16">
          <Bot className="w-16 h-16 mx-auto mb-4 text-gray-600" />
          <h3 className="text-lg font-medium text-white mb-2">No agents found</h3>
          <p className="text-gray-400 mb-6">Sync agents from your OpenClaw configuration</p>
          <button 
            onClick={handleSync}
            className="btn-primary"
          >
            Sync Agents
          </button>
        </div>
      ) : (
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
          {agents.map((agent) => (
            <div key={agent.id} className="card">
              <div className="flex items-start justify-between mb-3">
                <div className="p-2 bg-accent-purple/10 rounded-lg">
                  <Bot className="w-5 h-5 text-accent-purple" />
                </div>
                <span className={`badge ${agent.status === 'available' ? 'badge-green' : 'badge-gray'}`}>
                  {agent.status}
                </span>
              </div>
              <h3 className="font-medium text-white">{agent.name}</h3>
              {agent.notes && (
                <p className="text-sm text-gray-400 mt-1">{agent.notes}</p>
              )}
            </div>
          ))}
        </div>
      )}
    </div>
  )
}
