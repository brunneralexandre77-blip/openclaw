# Ralph Installation - COMPLETED

## Status: ✅ INSTALLED (Manual)

### Installation Method
Manual installation due to install.sh script issues.

### Location
- **Binaries:** ~/.local/bin/ralph, ~/.local/bin/ralph_loop.sh
- **Libraries:** ~/.ralph/lib/
- **Templates:** ~/.ralph/templates/

### Usage
Ralph is a per-project tool. To use:

```bash
# 1. Go to your project
cd /Users/milfred/nougat-website

# 2. Set up Ralph for this project
ralph-setup nouga-website

# 3. Run Ralph loop
ralph_loop.sh
```

### What Ralph Does
- Autonomous AI development loop for Claude Code
- Intelligent exit detection
- Rate limiting (100 calls/hour default)
- Continuous execution with requirements
- Circuit breaker pattern (stops if no progress)

### Configuration
- Config file: .ralphrc (created per project)
- Logs: .ralph/logs/
- Prompts: .ralph/PROMPT.md

### Next Steps
1. Set up Ralph for nouga-website project
2. Configure PROMPT.md with project requirements
3. Run ralph_loop.sh to start autonomous development

### Documentation
Full docs: https://github.com/frankbria/ralph-claude-code
