# Mission Control - OpenClaw Dashboard

A local-first mission control dashboard for managing OpenClaw projects, tasks, and automations.

## Features

- **Projects**: Create and manage OpenClaw projects
- **Tasks**: Kanban board with drag-and-drop task management
- **Task Execution**: Run tasks with real-time log streaming
- **Agents**: Manage OpenClaw agents and assignments
- **Scheduler**: Cron job management with node-cron
- **Chat**: Per-project chat with agents
- **Files**: Browse output directories and open in OS

## Tech Stack

- **Frontend**: React 18 + TypeScript + Vite + Tailwind CSS
- **Backend**: Node.js + Express + TypeScript
- **Database**: SQLite with Drizzle ORM
- **Real-time**: Socket.io

## Quick Start

### Prerequisites

- Node.js 20+
- pnpm (`npm install -g pnpm`)
- OpenClaw CLI installed

### 1. Install Dependencies

```bash
cd mission-control
pnpm install
```

### 2. Set Up Database

```bash
cd backend
pnpm db:migrate
```

### 3. Start Backend

```bash
cd backend
pnpm dev
```

Backend will run on http://localhost:3000

### 4. Start Frontend

```bash
cd frontend
pnpm dev
```

Frontend will run on http://localhost:3001

## Usage

1. Open http://localhost:3001
2. Create your first project
3. Add tasks to the project
4. Run tasks and see real-time logs
5. Schedule recurring jobs

## Development

### Project Structure

```
mission-control/
├── backend/
│   ├── src/
│   │   ├── db/           # Database schema and connection
│   │   ├── routes/       # API routes
│   │   ├── services/     # Business logic
│   │   └── index.ts      # Server entry
│   └── package.json
├── frontend/
│   ├── src/
│   │   ├── components/   # UI components
│   │   ├── pages/        # Page components
│   │   ├── api.ts        # API client
│   │   ├── store.ts      # Zustand store
│   │   └── App.tsx       # Main app
│   └── package.json
└── README.md
```

### Key Commands

```bash
# Install all dependencies
pnpm install

# Run backend only
pnpm --filter backend dev

# Run frontend only
pnpm --filter frontend dev

# Run database studio
pnpm --filter backend db:studio

# Build for production
pnpm build
```

## Configuration

### Environment Variables

Create `.env` in `backend/`:

```env
PORT=3000
OPENCLAW_CLI=openclaw
OPENCLAW_STUB=true  # Set to false for real OpenClaw integration
```

### OpenClaw Integration

The app reads `~/.openclaw/openclaw.json` for agent configuration.

## Troubleshooting

**Port already in use**: Change ports in `vite.config.ts` (frontend) or `.env` (backend)

**Database locked**: Stop the backend server before running migrations

**CORS errors**: Ensure backend is running on port 3000

## License

MIT
