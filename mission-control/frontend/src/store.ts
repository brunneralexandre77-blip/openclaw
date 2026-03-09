import { create } from 'zustand'

interface Project {
  id: string
  name: string
  description?: string
  rootPath: string
  outputPath: string
  gitUrl?: string
  operationsCadence?: string
  createdAt: number
  updatedAt: number
  stats?: {
    total: number
    byStatus: Record<string, number>
  }
}

interface Task {
  id: string
  projectId: string
  parentId?: string
  title: string
  description?: string
  type: 'plan' | 'build' | 'ops'
  priority: 'low' | 'medium' | 'high' | 'urgent'
  status: 'backlog' | 'planned' | 'in-progress' | 'blocked' | 'done'
  dueDate?: number
  assigneeAgentId?: string
  outputFolder?: string
  createdAt: number
  updatedAt: number
  deliverables?: TaskDeliverable[]
  links?: TaskLink[]
}

interface TaskDeliverable {
  id: string
  taskId: string
  description: string
  completed: boolean
}

interface TaskLink {
  id: string
  taskId: string
  title?: string
  url: string
}

interface TaskRun {
  id: string
  taskId: string
  startedAt?: number
  endedAt?: number
  exitCode?: number
  status: 'running' | 'completed' | 'failed' | 'cancelled'
  logFilePath?: string
  baselineFiles?: string
  producedFiles?: string
  createdAt: number
}

interface Agent {
  id: string
  name: string
  openclawAgentId?: string
  notes?: string
  capabilities?: string
  status: string
  createdAt: number
}

interface SchedulerJob {
  id: string
  name: string
  projectId: string
  jobType: 'run_task' | 'agent_prompt' | 'maintenance_script'
  taskId?: string
  agentId?: string
  prompt?: string
  scriptPath?: string
  cronExpression: string
  timezone: string
  enabled: boolean
  allowOverlap: boolean
  timeoutSeconds: number
  maxRetries: number
  createdAt: number
  updatedAt: number
  lastRun?: any
}

interface AppState {
  // Projects
  projects: Project[]
  currentProject: Project | null
  setProjects: (projects: Project[]) => void
  setCurrentProject: (project: Project | null) => void
  addProject: (project: Project) => void
  updateProject: (project: Project) => void
  removeProject: (id: string) => void
  
  // Tasks
  tasks: Task[]
  currentTask: Task | null
  setTasks: (tasks: Task[]) => void
  setCurrentTask: (task: Task | null) => void
  addTask: (task: Task) => void
  updateTask: (task: Task) => void
  removeTask: (id: string) => void
  updateTaskStatus: (id: string, status: Task['status']) => void
  
  // Task Runs
  taskRuns: Record<string, TaskRun[]>
  currentRun: TaskRun | null
  setTaskRuns: (taskId: string, runs: TaskRun[]) => void
  addTaskRun: (run: TaskRun) => void
  updateTaskRun: (run: TaskRun) => void
  setCurrentRun: (run: TaskRun | null) => void
  
  // Agents
  agents: Agent[]
  setAgents: (agents: Agent[]) => void
  updateAgent: (agent: Agent) => void
  
  // Scheduler
  schedulerJobs: SchedulerJob[]
  setSchedulerJobs: (jobs: SchedulerJob[]) => void
  updateSchedulerJob: (job: SchedulerJob) => void
  removeSchedulerJob: (id: string) => void
  
  // Loading states
  loading: Record<string, boolean>
  setLoading: (key: string, value: boolean) => void
  
  // Errors
  errors: Record<string, string | null>
  setError: (key: string, error: string | null) => void
  clearError: (key: string) => void
}

export const useStore = create<AppState>((set, get) => ({
  // Projects
  projects: [],
  currentProject: null,
  setProjects: (projects) => set({ projects }),
  setCurrentProject: (project) => set({ currentProject: project }),
  addProject: (project) => set((state) => ({ 
    projects: [project, ...state.projects] 
  })),
  updateProject: (project) => set((state) => ({
    projects: state.projects.map((p) => (p.id === project.id ? project : p)),
  })),
  removeProject: (id) => set((state) => ({
    projects: state.projects.filter((p) => p.id !== id),
  })),
  
  // Tasks
  tasks: [],
  currentTask: null,
  setTasks: (tasks) => set({ tasks }),
  setCurrentTask: (task) => set({ currentTask: task }),
  addTask: (task) => set((state) => ({ 
    tasks: [task, ...state.tasks] 
  })),
  updateTask: (task) => set((state) => ({
    tasks: state.tasks.map((t) => (t.id === task.id ? task : t)),
  })),
  removeTask: (id) => set((state) => ({
    tasks: state.tasks.filter((t) => t.id !== id),
  })),
  updateTaskStatus: (id, status) => set((state) => ({
    tasks: state.tasks.map((t) => 
      t.id === id ? { ...t, status, updatedAt: Date.now() } : t
    ),
  })),
  
  // Task Runs
  taskRuns: {},
  currentRun: null,
  setTaskRuns: (taskId, runs) => set((state) => ({
    taskRuns: { ...state.taskRuns, [taskId]: runs },
  })),
  addTaskRun: (run) => set((state) => ({
    taskRuns: {
      ...state.taskRuns,
      [run.taskId]: [run, ...(state.taskRuns[run.taskId] || [])],
    },
  })),
  updateTaskRun: (run) => set((state) => ({
    taskRuns: {
      ...state.taskRuns,
      [run.taskId]: (state.taskRuns[run.taskId] || []).map((r) =>
        r.id === run.id ? run : r
      ),
    },
  })),
  setCurrentRun: (run) => set({ currentRun: run }),
  
  // Agents
  agents: [],
  setAgents: (agents) => set({ agents }),
  updateAgent: (agent) => set((state) => ({
    agents: state.agents.map((a) => (a.id === agent.id ? agent : a)),
  })),
  
  // Scheduler
  schedulerJobs: [],
  setSchedulerJobs: (jobs) => set({ schedulerJobs: jobs }),
  updateSchedulerJob: (job) => set((state) => ({
    schedulerJobs: state.schedulerJobs.map((j) => (j.id === job.id ? job : j)),
  })),
  removeSchedulerJob: (id) => set((state) => ({
    schedulerJobs: state.schedulerJobs.filter((j) => j.id !== id),
  })),
  
  // Loading
  loading: {},
  setLoading: (key, value) => set((state) => ({
    loading: { ...state.loading, [key]: value },
  })),
  
  // Errors
  errors: {},
  setError: (key, error) => set((state) => ({
    errors: { ...state.errors, [key]: error },
  })),
  clearError: (key) => set((state) => ({
    errors: { ...state.errors, [key]: null },
  })),
}))
