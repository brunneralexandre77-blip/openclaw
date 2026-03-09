import { NavLink } from 'react-router-dom'
import { 
  LayoutDashboard, 
  FolderKanban, 
  PlayCircle, 
  FolderOpen,
  Settings,
  Rocket,
  RefreshCw
} from 'lucide-react'
import { useState } from 'react'
import axios from 'axios'

const navigation = [
  { name: 'Dashboard', href: '/', icon: LayoutDashboard },
  { name: 'Projects', href: '/projects', icon: FolderKanban },
  { name: 'Executions', href: '/executions', icon: PlayCircle },
  { name: 'Files', href: '/files', icon: FolderOpen },
  { name: 'Settings', href: '/settings', icon: Settings },
]

export function Sidebar() {
  const [syncing, setSyncing] = useState(false)

  const handleSync = async () => {
    setSyncing(true)
    try {
      await axios.post('/api/sync')
      window.location.reload()
    } catch (error) {
      console.error('Sync failed:', error)
    } finally {
      setSyncing(false)
    }
  }

  return (
    <aside className="w-64 bg-background-secondary border-r border-border-subtle flex flex-col">
      <div className="h-16 flex items-center px-6 border-b border-border-subtle">
        <Rocket className="w-6 h-6 text-accent-cyan mr-3" />
        <span className="font-bold text-lg">Mission Control</span>
      </div>

      <div className="px-4 py-3">
        <button
          onClick={handleSync}
          disabled={syncing}
          className="w-full flex items-center justify-center px-3 py-2 bg-accent-cyan/10 text-accent-cyan rounded-lg hover:bg-accent-cyan/20 transition-colors text-sm font-medium"
        >
          <RefreshCw className={`w-4 h-4 mr-2 ${syncing ? 'animate-spin' : ''}`} />
          {syncing ? 'Syncing...' : 'Sync from Plane'}
        </button>
      </div>

      <nav className="flex-1 px-4 py-2 space-y-1">
        {navigation.map((item) => (
          <NavLink
            key={item.name}
            to={item.href}
            className={({ isActive }) =>
              `flex items-center px-3 py-2.5 rounded-lg text-sm font-medium transition-colors ${
                isActive
                  ? 'bg-accent-cyan/10 text-accent-cyan'
                  : 'text-gray-400 hover:text-white hover:bg-white/5'
              }`
            }
          >
            <item.icon className="w-5 h-5 mr-3" />
            {item.name}
          </NavLink>
        ))}
      </nav>

      <div className="p-4 border-t border-border-subtle">
        <div className="flex items-center text-xs text-gray-500">
          <div className="w-2 h-2 rounded-full bg-accent-green mr-2" />
          Connected to Plane
        </div>
      </div>
    </aside>
  )
}
