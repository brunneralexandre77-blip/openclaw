import { useMemo } from 'react'
import { useNavigate } from 'react-router-dom'
import { useStore } from '../../store'

const STATUS_COLORS: Record<string, { bar: string; barLight: string; text: string }> = {
  backlog:      { bar: 'bg-gray-500',        barLight: 'bg-gray-700',        text: 'text-gray-400' },
  planned:      { bar: 'bg-accent-cyan',     barLight: 'bg-accent-cyan/40',  text: 'text-accent-cyan' },
  'in-progress':{ bar: 'bg-accent-amber',    barLight: 'bg-accent-amber/40', text: 'text-accent-amber' },
  blocked:      { bar: 'bg-accent-red',      barLight: 'bg-accent-red/40',   text: 'text-accent-red' },
  done:         { bar: 'bg-accent-green',    barLight: 'bg-accent-green/40', text: 'text-accent-green' },
}

const MS_PER_WEEK = 7 * 24 * 60 * 60 * 1000

function startOfWeek(ts: number): number {
  const d = new Date(ts)
  const day = d.getDay() // 0=Sun
  d.setHours(0, 0, 0, 0)
  d.setDate(d.getDate() - day)
  return d.getTime()
}

function formatWeekLabel(ts: number): string {
  const d = new Date(ts)
  return `${d.toLocaleString('default', { month: 'short' })} ${d.getDate()}`
}

interface GanttTask {
  id: string
  title: string
  status: string
  startMs: number
  endMs: number
  isSubtask: boolean
}

interface TasksGanttProps {
  projectId: string
}

export function TasksGantt({ projectId }: TasksGanttProps) {
  const navigate = useNavigate()
  const { tasks } = useStore()

  const projectTasks = tasks.filter(t => t.projectId === projectId)

  // Build ordered list: main tasks first, subtasks immediately after their parent
  const orderedTasks = useMemo(() => {
    const mainTasks = projectTasks.filter(t => !t.parentId)
    const subtasksByParent: Record<string, typeof projectTasks> = {}
    projectTasks.filter(t => t.parentId).forEach(t => {
      if (!subtasksByParent[t.parentId!]) subtasksByParent[t.parentId!] = []
      subtasksByParent[t.parentId!].push(t)
    })

    const result: Array<{ task: typeof projectTasks[0]; isSubtask: boolean }> = []
    for (const main of mainTasks) {
      result.push({ task: main, isSubtask: false })
      for (const sub of subtasksByParent[main.id] || []) {
        result.push({ task: sub, isSubtask: true })
      }
    }
    // Also add orphaned subtasks (parentId set but parent not in list)
    const parentIds = new Set(mainTasks.map(t => t.id))
    projectTasks.filter(t => t.parentId && !parentIds.has(t.parentId)).forEach(t => {
      result.push({ task: t, isSubtask: true })
    })
    return result
  }, [projectTasks])

  // Calculate timeline bounds
  const { timelineStart, timelineEnd, weeks } = useMemo(() => {
    if (orderedTasks.length === 0) {
      const now = startOfWeek(Date.now())
      const end = now + 8 * MS_PER_WEEK
      const weeks: number[] = []
      for (let w = now; w <= end; w += MS_PER_WEEK) weeks.push(w)
      return { timelineStart: now, timelineEnd: end, weeks }
    }

    let minMs = Infinity
    let maxMs = -Infinity
    for (const { task } of orderedTasks) {
      minMs = Math.min(minMs, task.createdAt)
      if (task.dueDate) maxMs = Math.max(maxMs, task.dueDate)
      else maxMs = Math.max(maxMs, task.createdAt + MS_PER_WEEK * 2)
    }

    // Snap to week boundaries with 1 week padding each side
    const start = startOfWeek(minMs) - MS_PER_WEEK
    const end = startOfWeek(maxMs) + 2 * MS_PER_WEEK
    const totalMs = end - start

    const weeks: number[] = []
    for (let w = start; w <= end; w += MS_PER_WEEK) weeks.push(w)

    return { timelineStart: start, timelineEnd: end, totalMs, weeks }
  }, [orderedTasks])

  const totalMs = timelineEnd - timelineStart

  function barStyle(task: { createdAt: number; dueDate?: number }) {
    const start = Math.max(task.createdAt, timelineStart)
    const end = task.dueDate
      ? Math.min(task.dueDate, timelineEnd)
      : Math.min(task.createdAt + MS_PER_WEEK, timelineEnd)

    const left = ((start - timelineStart) / totalMs) * 100
    const width = Math.max(((end - start) / totalMs) * 100, 0.5)
    return { left: `${left}%`, width: `${width}%` }
  }

  if (orderedTasks.length === 0) {
    return (
      <div className="flex items-center justify-center h-64 text-gray-500">
        No tasks to display on timeline.
      </div>
    )
  }

  const NAME_COL_WIDTH = 220

  return (
    <div className="overflow-x-auto">
      <div style={{ minWidth: NAME_COL_WIDTH + weeks.length * 80 }}>
        {/* Header row */}
        <div className="flex border-b border-border-subtle sticky top-0 bg-background-secondary z-10">
          {/* Name column header */}
          <div
            style={{ width: NAME_COL_WIDTH, minWidth: NAME_COL_WIDTH }}
            className="flex-shrink-0 px-3 py-2 text-xs font-semibold text-gray-400 uppercase tracking-wider border-r border-border-subtle"
          >
            Task
          </div>
          {/* Week headers */}
          <div className="flex flex-1">
            {weeks.map((weekMs) => (
              <div
                key={weekMs}
                style={{ width: 80, minWidth: 80 }}
                className="flex-shrink-0 px-1 py-2 text-xs text-gray-500 text-center border-r border-border-subtle/30"
              >
                {formatWeekLabel(weekMs)}
              </div>
            ))}
          </div>
        </div>

        {/* Task rows */}
        {orderedTasks.map(({ task, isSubtask }) => {
          const colors = STATUS_COLORS[task.status] || STATUS_COLORS['backlog']
          const bs = barStyle(task)

          return (
            <div
              key={task.id}
              className="flex items-center border-b border-border-subtle/40 hover:bg-white/5 cursor-pointer group"
              style={{ height: 40 }}
              onClick={() => navigate(`/tasks/${task.id}`)}
            >
              {/* Name column */}
              <div
                style={{ width: NAME_COL_WIDTH, minWidth: NAME_COL_WIDTH }}
                className="flex-shrink-0 flex items-center px-3 border-r border-border-subtle overflow-hidden"
              >
                {isSubtask && (
                  <span className="mr-2 text-gray-600 flex-shrink-0">↳</span>
                )}
                <span
                  className={`truncate text-sm ${
                    isSubtask
                      ? `${colors.text} font-normal`
                      : 'text-white font-semibold'
                  }`}
                  style={isSubtask ? { fontSize: '0.8rem' } : undefined}
                >
                  {task.title}
                </span>
              </div>

              {/* Timeline column */}
              <div className="flex-1 relative" style={{ height: 40 }}>
                {/* Week grid lines */}
                <div className="absolute inset-0 flex pointer-events-none">
                  {weeks.map((weekMs) => (
                    <div
                      key={weekMs}
                      style={{ width: 80, minWidth: 80 }}
                      className="flex-shrink-0 border-r border-border-subtle/20 h-full"
                    />
                  ))}
                </div>

                {/* Bar */}
                <div
                  className={`absolute top-1/2 -translate-y-1/2 rounded-sm ${
                    isSubtask ? colors.barLight : colors.bar
                  }`}
                  style={{
                    left: bs.left,
                    width: bs.width,
                    height: isSubtask ? 10 : 16,
                  }}
                />
              </div>
            </div>
          )
        })}
      </div>
    </div>
  )
}
