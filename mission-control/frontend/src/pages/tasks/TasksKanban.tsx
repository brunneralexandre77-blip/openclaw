import { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import {
  DndContext,
  closestCenter,
  KeyboardSensor,
  PointerSensor,
  useSensor,
  useSensors,
} from '@dnd-kit/core'
import {
  SortableContext,
  sortableKeyboardCoordinates,
  verticalListSortingStrategy,
  useSortable
} from '@dnd-kit/sortable'
import { CSS } from '@dnd-kit/utilities'
import { Plus, Calendar, User, Columns, GanttChartSquare } from 'lucide-react'
import { useStore } from '../../store'
import { tasksApi } from '../../api'
import { TasksGantt } from './TasksGantt'

const COLUMNS = [
  { id: 'backlog', title: 'Backlog', color: 'gray' },
  { id: 'planned', title: 'Planned', color: 'cyan' },
  { id: 'in-progress', title: 'In Progress', color: 'purple' },
  { id: 'blocked', title: 'Blocked', color: 'red' },
  { id: 'done', title: 'Done', color: 'green' },
]

type ViewMode = 'kanban' | 'gantt'

export function TasksKanban() {
  const { id: projectId } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const { tasks, setTasks, updateTaskStatus } = useStore()
  const [loading, setLoading] = useState(true)
  const [activeId, setActiveId] = useState<string | null>(null)
  const [viewMode, setViewMode] = useState<ViewMode>('kanban')

  const sensors = useSensors(
    useSensor(PointerSensor),
    useSensor(KeyboardSensor, {
      coordinateGetter: sortableKeyboardCoordinates,
    })
  )

  useEffect(() => {
    if (projectId) {
      loadTasks()
    }
  }, [projectId])

  const loadTasks = async () => {
    setLoading(true)
    try {
      const data = await tasksApi.list(projectId)
      setTasks(data)
    } catch (error) {
      console.error('Failed to load tasks:', error)
    } finally {
      setLoading(false)
    }
  }

  const handleDragStart = (event: any) => {
    setActiveId(event.active.id)
  }

  const handleDragEnd = async (event: any) => {
    const { active, over } = event
    setActiveId(null)

    if (!over) return

    const taskId = active.id
    const newStatus = over.id

    if (COLUMNS.some(col => col.id === newStatus)) {
      // Dropped on a column
      updateTaskStatus(taskId, newStatus)
      try {
        await tasksApi.update(taskId, { status: newStatus })
      } catch (error) {
        console.error('Failed to update task status:', error)
      }
    }
  }

  const tasksByColumn = COLUMNS.reduce((acc, column) => {
    acc[column.id] = tasks.filter(t => t.status === column.id && t.projectId === projectId)
    return acc
  }, {} as Record<string, any[]>)

  if (loading) {
    return (
      <div className="flex items-center justify-center h-64">
        <div className="text-gray-400">Loading tasks...</div>
      </div>
    )
  }

  return (
    <DndContext
      sensors={sensors}
      collisionDetection={closestCenter}
      onDragStart={handleDragStart}
      onDragEnd={handleDragEnd}
    >
      <div className="h-full">
        <div className="flex items-center justify-between mb-6">
          <h1 className="text-2xl font-bold text-white">Tasks</h1>
          <div className="flex items-center space-x-2">
            {/* View toggle */}
            <div className="flex items-center bg-background-tertiary rounded-lg p-1 border border-border-subtle">
              <button
                onClick={() => setViewMode('kanban')}
                className={`flex items-center px-3 py-1.5 rounded text-sm transition-colors ${
                  viewMode === 'kanban'
                    ? 'bg-accent-cyan text-background-primary font-medium'
                    : 'text-gray-400 hover:text-white'
                }`}
              >
                <Columns className="w-4 h-4 mr-1.5" />
                Kanban
              </button>
              <button
                onClick={() => setViewMode('gantt')}
                className={`flex items-center px-3 py-1.5 rounded text-sm transition-colors ${
                  viewMode === 'gantt'
                    ? 'bg-accent-cyan text-background-primary font-medium'
                    : 'text-gray-400 hover:text-white'
                }`}
              >
                <GanttChartSquare className="w-4 h-4 mr-1.5" />
                Gantt
              </button>
            </div>
            <button
              onClick={() => {}}
              className="btn-primary flex items-center"
            >
              <Plus className="w-4 h-4 mr-2" />
              New Task
            </button>
          </div>
        </div>

        {viewMode === 'gantt' ? (
          <div className="card overflow-hidden p-0">
            <TasksGantt projectId={projectId!} />
          </div>
        ) : (
          <div className="flex space-x-4 overflow-x-auto pb-4">
            {COLUMNS.map((column) => (
              <KanbanColumn
                key={column.id}
                column={column}
                tasks={tasksByColumn[column.id] || []}
                onTaskClick={(taskId: string) => navigate(`/tasks/${taskId}`)}
              />
            ))}
          </div>
        )}
      </div>
    </DndContext>
  )
}

function KanbanColumn({ 
  column, 
  tasks,
  onTaskClick 
}: { 
  column: typeof COLUMNS[0]
  tasks: any[]
  onTaskClick: (taskId: string) => void
}) {
  const colorClasses: Record<string, string> = {
    gray: 'border-gray-600',
    cyan: 'border-accent-cyan',
    purple: 'border-accent-purple',
    red: 'border-accent-red',
    green: 'border-accent-green',
  }

  return (
    <div 
      className={`kanban-column min-w-[280px] w-[280px] border-t-2 ${colorClasses[column.color]}`}
    >
      <div className="flex items-center justify-between mb-3">
        <h3 className="font-semibold text-white">{column.title}</h3>
        <span className="badge badge-gray">{tasks.length}</span>
      </div>

      <SortableContext
        items={tasks.map(t => t.id)}
        strategy={verticalListSortingStrategy}
      >
        <div className="space-y-2">
          {tasks.map((task) => (
            <SortableTaskCard 
              key={task.id} 
              task={task} 
              onClick={() => onTaskClick(task.id)}
            />
          ))}
        </div>
      </SortableContext>
    </div>
  )
}

function SortableTaskCard({ task, onClick }: { task: any; onClick: () => void }) {
  const {
    attributes,
    listeners,
    setNodeRef,
    transform,
    transition,
    isDragging
  } = useSortable({ id: task.id })

  const style = {
    transform: CSS.Transform.toString(transform),
    transition,
    opacity: isDragging ? 0.5 : 1,
  }

  const priorityColors: Record<string, string> = {
    low: 'text-gray-400',
    medium: 'text-accent-cyan',
    high: 'text-accent-amber',
    urgent: 'text-accent-red',
  }

  const typeLabels: Record<string, string> = {
    plan: 'Plan',
    build: 'Build',
    ops: 'Ops',
  }

  return (
    <div
      ref={setNodeRef}
      style={style}
      {...attributes}
      {...listeners}
      onClick={onClick}
      className="kanban-card"
    >
      <div className="flex items-start justify-between mb-2">
        <span className={`text-xs font-medium ${priorityColors[task.priority]}`}>
          {task.priority}
        </span>
        <span className="text-xs text-gray-500">{typeLabels[task.type]}</span>
      </div>
      
      <h4 className="font-medium text-white text-sm mb-3">{task.title}</h4>
      
      <div className="flex items-center justify-between text-xs text-gray-500">
        <div className="flex items-center space-x-2">
          {task.dueDate && (
            <span className="flex items-center">
              <Calendar className="w-3 h-3 mr-1" />
              {new Date(task.dueDate).toLocaleDateString()}
            </span>
          )}
        </div>
        {task.assigneeAgentId && (
          <div className="flex items-center">
            <User className="w-3 h-3 mr-1" />
            <span>Agent</span>
          </div>
        )}
      </div>
    </div>
  )
}
