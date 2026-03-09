import axios from 'axios'

const api = axios.create({
  baseURL: '/api',
  headers: {
    'Content-Type': 'application/json',
  },
})

// Request interceptor
api.interceptors.request.use(
  (config) => {
    // Add auth token if needed
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

// Response interceptor
api.interceptors.response.use(
  (response) => response.data,
  (error) => {
    const message = error.response?.data?.error || error.message
    console.error('API Error:', message)
    return Promise.reject(new Error(message))
  }
)

// Projects
export const projectsApi = {
  list: () => api.get('/projects'),
  get: (id: string) => api.get(`/projects/${id}`),
  create: (data: any) => api.post('/projects', data),
  update: (id: string, data: any) => api.put(`/projects/${id}`, data),
  delete: (id: string) => api.delete(`/projects/${id}`),
}

// Tasks
export const tasksApi = {
  list: (projectId?: string) => api.get('/tasks', { params: { projectId } }),
  get: (id: string) => api.get(`/tasks/${id}`),
  create: (data: any) => api.post('/tasks', data),
  update: (id: string, data: any) => api.put(`/tasks/${id}`, data),
  delete: (id: string) => api.delete(`/tasks/${id}`),
  run: (id: string) => api.post(`/tasks/${id}/run`),
  getRuns: (id: string) => api.get(`/tasks/${id}/runs`),
  getLogs: (runId: string) => api.get(`/runs/${runId}/logs`),
}

// Agents
export const agentsApi = {
  list: () => api.get('/agents'),
  sync: () => api.post('/agents/sync'),
  update: (id: string, data: any) => api.put(`/agents/${id}`, data),
  assign: (projectId: string, data: any) => api.post(`/projects/${projectId}/agents`, data),
  unassign: (projectId: string, agentId: string) => api.delete(`/projects/${projectId}/agents/${agentId}`),
}

// Scheduler
export const schedulerApi = {
  list: () => api.get('/scheduler/jobs'),
  create: (data: any) => api.post('/scheduler/jobs', data),
  update: (id: string, data: any) => api.put(`/scheduler/jobs/${id}`, data),
  delete: (id: string) => api.delete(`/scheduler/jobs/${id}`),
  toggle: (id: string) => api.post(`/scheduler/jobs/${id}/toggle`),
  runNow: (id: string) => api.post(`/scheduler/jobs/${id}/run`),
  getLogs: (id: string) => api.get(`/scheduler/jobs/${id}/logs`),
}

// Files
export const filesApi = {
  list: (projectId: string) => api.get(`/projects/${projectId}/files`),
  search: (projectId: string, query: string) => api.get(`/projects/${projectId}/files/search`, { params: { q: query } }),
  openFolder: (path: string) => api.post('/files/open-folder', { path }),
}

// Settings
export const settingsApi = {
  get: () => api.get('/settings'),
  update: (data: any) => api.put('/settings', data),
  getOpenClawConfig: () => api.get('/settings/openclaw-config'),
}

export default api
