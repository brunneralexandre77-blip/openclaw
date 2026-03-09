import { useState } from 'react'
import { X } from 'lucide-react'
import { projectsApi } from '../../api'

interface CreateProjectModalProps {
  project?: any
  onClose: () => void
  onSuccess: () => void
}

export function CreateProjectModal({ project, onClose, onSuccess }: CreateProjectModalProps) {
  const isEditing = !!project
  const [formData, setFormData] = useState({
    name: project?.name || '',
    description: project?.description || '',
    rootPath: project?.rootPath || '',
    outputPath: project?.outputPath || '',
    gitUrl: project?.gitUrl || '',
    operationsCadence: project?.operationsCadence || 'weekly',
  })
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    setSaving(true)
    setError(null)

    try {
      if (isEditing) {
        await projectsApi.update(project.id, formData)
      } else {
        await projectsApi.create(formData)
      }
      onSuccess()
    } catch (err: any) {
      setError(err.message || 'Failed to save project')
    } finally {
      setSaving(false)
    }
  }

  return (
    <div className="fixed inset-0 bg-black/70 flex items-center justify-center z-50">
      <div className="bg-background-secondary border border-border-subtle rounded-xl w-full max-w-lg max-h-[90vh] overflow-auto">
        {/* Header */}
        <div className="flex items-center justify-between px-6 py-4 border-b border-border-subtle">
          <h2 className="text-lg font-semibold text-white">
            {isEditing ? 'Edit Project' : 'New Project'}
          </h2>
          <button onClick={onClose} className="text-gray-400 hover:text-white">
            <X className="w-5 h-5" />
          </button>
        </div>

        {/* Form */}
        <form onSubmit={handleSubmit} className="p-6 space-y-4">
          {error && (
            <div className="bg-accent-red/10 border border-accent-red/30 text-accent-red px-4 py-3 rounded-lg text-sm">
              {error}
            </div>
          )}

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-1.5">
              Project Name <span className="text-accent-red">*</span>
            </label>
            <input
              type="text"
              required
              value={formData.name}
              onChange={(e) => setFormData({ ...formData, name: e.target.value })}
              className="input w-full"
              placeholder="My Awesome Project"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-1.5">
              Description
            </label>
            <textarea
              value={formData.description}
              onChange={(e) => setFormData({ ...formData, description: e.target.value })}
              className="input w-full h-20 resize-none"
              placeholder="Brief description of the project..."
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-1.5">
              Working Directory <span className="text-accent-red">*</span>
            </label>
            <input
              type="text"
              required
              value={formData.rootPath}
              onChange={(e) => setFormData({ ...formData, rootPath: e.target.value })}
              className="input w-full"
              placeholder="~/.openclaw/workspace/my-project"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-1.5">
              Output Directory <span className="text-accent-red">*</span>
            </label>
            <input
              type="text"
              required
              value={formData.outputPath}
              onChange={(e) => setFormData({ ...formData, outputPath: e.target.value })}
              className="input w-full"
              placeholder="~/.openclaw/workspace/my-project/outputs"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-1.5">
              Git Repository URL
            </label>
            <input
              type="url"
              value={formData.gitUrl}
              onChange={(e) => setFormData({ ...formData, gitUrl: e.target.value })}
              className="input w-full"
              placeholder="https://github.com/user/repo"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-300 mb-1.5">
              Operations Cadence
            </label>
            <select
              value={formData.operationsCadence}
              onChange={(e) => setFormData({ ...formData, operationsCadence: e.target.value })}
              className="input w-full"
            >
              <option value="daily">Daily</option>
              <option value="weekly">Weekly</option>
              <option value="biweekly">Bi-weekly</option>
              <option value="monthly">Monthly</option>
            </select>
          </div>

          {/* Actions */}
          <div className="flex justify-end space-x-3 pt-4">
            <button
              type="button"
              onClick={onClose}
              className="btn-ghost"
              disabled={saving}
            >
              Cancel
            </button>
            <button
              type="submit"
              className="btn-primary"
              disabled={saving}
            >
              {saving ? 'Saving...' : isEditing ? 'Update Project' : 'Create Project'}
            </button>
          </div>
        </form>
      </div>
    </div>
  )
}
