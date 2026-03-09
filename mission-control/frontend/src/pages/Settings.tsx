import { useState } from 'react'
import { Settings, Save } from 'lucide-react'

export function SettingsPage() {
  const [config, setConfig] = useState({
    openclawPath: '~/.openclaw',
    defaultOutputPath: '~/.openclaw/workspace/outputs',
    allowlistedPaths: ['~/.openclaw/workspace'],
  })
  const [saving, setSaving] = useState(false)

  const handleSave = async () => {
    setSaving(true)
    // Save settings API call would go here
    await new Promise(r => setTimeout(r, 500))
    setSaving(false)
  }

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-2xl font-bold text-white">Settings</h1>
        <p className="text-gray-400 mt-1">Configure Mission Control</p>
      </div>

      <div className="card space-y-6">
        <div>
          <h3 className="font-semibold text-white mb-4 flex items-center">
            <Settings className="w-5 h-5 mr-2" />
            General Settings
          </h3>
          
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1.5">
                OpenClaw Config Path
              </label>
              <input
                type="text"
                value={config.openclawPath}
                onChange={(e) => setConfig({ ...config, openclawPath: e.target.value })}
                className="input w-full"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1.5">
                Default Output Path
              </label>
              <input
                type="text"
                value={config.defaultOutputPath}
                onChange={(e) => setConfig({ ...config, defaultOutputPath: e.target.value })}
                className="input w-full"
              />
            </div>

            <div>
              <label className="block text-sm font-medium text-gray-300 mb-1.5">
                Allowlisted Paths (one per line)
              </label>
              <textarea
                value={config.allowlistedPaths.join('\n')}
                onChange={(e) => setConfig({ ...config, allowlistedPaths: e.target.value.split('\n') })}
                className="input w-full h-24 resize-none"
              />
            </div>
          </div>
        </div>

        <div className="flex justify-end pt-4 border-t border-border-subtle">
          <button 
            onClick={handleSave}
            disabled={saving}
            className="btn-primary flex items-center"
          >
            <Save className="w-4 h-4 mr-2" />
            {saving ? 'Saving...' : 'Save Settings'}
          </button>
        </div>
      </div>

      <div className="card">
        <h3 className="font-semibold text-white mb-4">About</h3>
        <p className="text-gray-400 text-sm">
          Mission Control v1.0.0<br />
          OpenClaw Dashboard for managing projects, tasks, and automations.
        </p>
      </div>
    </div>
  )
}
