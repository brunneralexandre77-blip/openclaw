

---

## 🖥️ PARKING LOT ID #23: Cursor IDE + .cursorrules Skills

**Date Added:** February 24, 2026  
**Category:** Development Tools / IDE Configuration  
**Priority:** MEDIUM-HIGH (Complements Claude Code)  
**Status:** ⏳ Assessment Complete - RECOMMENDED

---

## What is Cursor?

**Cursor** is an AI-powered code editor (fork of VS Code) with deep AI integration:
- Built-in AI chat and code generation
- Autocomplete with AI predictions
- Composer feature (multi-file edits)
- Agent mode (autonomous coding)
- **.cursorrules files** for custom AI behavior

---

## What are .cursorrules?

**.cursorrules** = Custom instruction files that tell Cursor AI how to behave in your project:

```
Project Root/
├── .cursorrules          ← Custom rules for Cursor AI
├── src/
├── package.json
└── ...
```

**Think of it as:** A "system prompt" for your project's AI assistant

---

## Why Use .cursorrules?

✅ **Consistency** - Enforce coding standards automatically  
✅ **Context** - Tell AI about your architecture, libraries, patterns  
✅ **Productivity** - Less manual editing of AI-generated code  
✅ **Team Alignment** - Shared rules = consistent AI help for all  
✅ **Project Knowledge** - AI understands your specific setup  

---

## Examples of .cursorrules

### For Mission Control (React + Node):
```markdown
# Mission Control - Cursor Rules

## Tech Stack
- React 18 with TypeScript
- Node.js backend with Express
- SQLite for database
- Tailwind CSS for styling

## Code Style
- Use functional components with hooks
- Prefer async/await over promises
- Use semantic variable names
- Add JSDoc comments for functions

## Architecture Patterns
- MVC pattern for backend
- Component-based frontend
- API routes in /routes folder
- Database models in /models folder

## Naming Conventions
- Components: PascalCase (e.g., TaskBoard.tsx)
- Functions: camelCase (e.g., getTaskById)
- Constants: UPPER_SNAKE_CASE
- Files: kebab-case for non-components

## When Generating Code
- Always include error handling
- Use TypeScript types strictly
- Follow existing file structure
- Import from @/ alias for project files
```

### For Gordon (Python Trading):
```markdown
# Gordon Trading Bot - Cursor Rules

## Tech Stack
- Python 3.9+
- Binance Futures API
- Pandas for data analysis
- Async/await for API calls

## Code Patterns
- Use type hints for all functions
- Handle API errors with try/except
- Log all trading actions
- Validate inputs before API calls

## Risk Management
- Never hardcode API keys
- Always check position size limits
- Verify stop-loss before entry
- Log P&L calculations

## When Editing
- Maintain backward compatibility
- Test with paper trading first
- Document strategy changes
- Update risk parameters carefully
```

---

## Should You Install Cursor?

### ✅ YES, If You:
- Write code regularly
- Want AI assistance in IDE (not just terminal)
- Work on multiple projects
- Want consistent AI behavior per project
- Prefer visual editing over terminal

### Comparison: Claude Code vs Cursor

| Feature | Claude Code (CLI) | Cursor (IDE) |
|---------|-------------------|--------------|
| **Interface** | Terminal | Visual editor |
| **AI Chat** | ✓ | ✓ |
| **Code Edit** | ✓ (files) | ✓ (inline) |
| **Autocomplete** | ✗ | ✓ |
| **Multi-file** | ✓ | ✓ (Composer) |
| **.cursorrules** | N/A | ✓ |
| **Best For** | Quick tasks, scripting | Extended coding sessions |

### Recommendation:
**Use BOTH** - They complement each other:
- **Cursor**: For major development work (Mission Control)
- **Claude Code**: For quick terminal tasks, git, automation

---

## Installation

```bash
# Download Cursor
curl -L "https://www.cursor.com/api/download?platform=darwin" -o cursor.dmg

# Or install via Homebrew
brew install --cask cursor

# Launch and sign in
open /Applications/Cursor.app
```

---

## Creating .cursorrules Files

### For Your Projects:

**1. Mission Control Dashboard**
```bash
# Create at project root
cat > ~/openclaw/workspace/mission-control/.cursorrules << 'EOF'
# Mission Control - AI Assistant Rules

## Technology Stack
- Frontend: React 18 + TypeScript + Tailwind
- Backend: Node.js + Express + TypeScript
- Database: SQLite
- State: React Context + useReducer

## Code Patterns
- Use functional components
- Prefer async/await
- Destructure props at component level
- Use semantic HTML elements

## File Organization
- /src/components - React components
- /src/lib - Utility functions
- /src/hooks - Custom React hooks
- /src/types - TypeScript interfaces
- /server - Express backend

## When Generating
- Follow existing patterns
- Add error boundaries
- Include loading states
- Use existing UI components
EOF
```

**2. Gordon Trading Bot**
```bash
cat > ~/openclaw/workspace/.cursorrules << 'EOF'
# Gordon Trading Bot Rules

## Tech Stack
- Python 3.9+
- Binance Futures API
- Async/await patterns
- Type hints required

## Risk Management Priority
1. Never risk more than 5% per trade
2. Always set stop-loss
3. Validate all calculations
4. Log every action

## Code Quality
- Use dataclasses for models
- Document complex strategies
- Handle API exceptions
- Write unit tests for utilities

## When Modifying
- Test on testnet first
- Verify position calculations
- Check for breaking changes
- Update documentation
EOF
```

---

## Available Skill Packs

**awesome-cursorrules GitHub repo includes:**
- React / Next.js rules
- Python / Django / FastAPI rules
- Node.js / Express rules
- TypeScript best practices
- Tailwind CSS patterns
- Docker configurations
- API development guidelines
- Testing standards

---

## Assessment: Do You Need This?

### ✅ HIGHLY RECOMMENDED

**Why for Alex Corp:**
1. **Mission Control** development will be faster with IDE AI
2. **Consistency** across all your Python/JS projects
3. **Team alignment** when you expand (shared rules)
4. **Learning** - Cursor helps you understand code better
5. **Productivity** - Inline AI beats terminal for long sessions

### When to Install:
- [ ] Before starting Mission Control Phase 1
- [ ] When you begin coding the dashboard
- [ ] For any major development project

---

## Next Steps

1. **Install Cursor**: Download from cursor.com
2. **Try it**: Open Mission Control folder
3. **Create .cursorrules**: Start with basic rules
4. **Iterate**: Add rules as you discover patterns

---

**Status:** Recommended for development work  
**Priority:** Install before Mission Control coding begins  
**Complements:** Claude Code (use both for different tasks)

---

*Idea #23 - Cursor IDE + .cursorrules - Logged Feb 24, 2026*
