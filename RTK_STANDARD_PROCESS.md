# RTK Token Optimization - Standard Operating Procedure

## What is RTK?
RTK (Rust Token Killer) reduces LLM token consumption by 60-90% on common CLI commands.

## Installation Status
✅ **INSTALLED** - Version 0.27.2
- Location: /opt/homebrew/bin/rtk
- Wrapper: /Users/milfred/.local/bin/claude-rtk

## How to Use

### Manual Usage (Current)
Prefix any CLI command with `rtk`:
```bash
rtk git status          # Instead of: git status
rtk ls -la              # Instead of: ls -la  
rtk cargo test          # Instead of: cargo test
rtk npm install         # Instead of: npm install
```

### Automatic Usage (Recommended)
Use the wrapper script:
```bash
claude-rtk              # Starts Claude with RTK enabled
```

Or set alias in ~/.zshrc:
```bash
echo 'alias claude="claude-rtk"' >> ~/.zshrc
source ~/.zshrc
```

## Expected Savings
| Command | Standard Tokens | RTK Tokens | Savings |
|---------|----------------|------------|---------|
| git status | 3,000 | 600 | -80% |
| ls/tree | 2,000 | 400 | -80% |
| cargo test | 25,000 | 2,500 | -90% |
| git diff | 10,000 | 2,500 | -75% |
| **Average** | - | - | **-80%** |

## Dashboard Integration
- ✅ RTK shown in Skills panel
- ✅ Status: Active
- ✅ Used by: All agents

## Monitoring
Track savings:
```bash
rtk gain    # Shows token savings statistics
```

## Next Steps
1. Test RTK with common commands
2. Configure automatic usage in Claude
3. Monitor token savings over time

## Update Check
Last updated: March 9, 2026
Next review: Weekly
