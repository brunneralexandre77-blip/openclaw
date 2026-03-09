# Universal Docker Sandboxing System for Alex Corp
**Updated:** February 23, 2026  
**Scope:** ALL agents, ALL projects, ALL experiments  
**Philosophy:** Everything containerized, everything isolated

---

## The Vision

**NOT:** Sandboxing just for Gordon trading experiments  
**YES:** Universal sandboxing for Alex Corp ecosystem

### Current State (Feb 23, 2026):
```
Mac Mini (Bare Metal)
├── Gordon (Python script, PID 27990)
├── Plane (Docker - already containerized ✅)
├── Content Agent (Python scripts)
├── Milfred (OpenClaw agent)
└── Everything else (scattered processes)
```

### Future State (With Universal Sandboxing):
```
Mac Mini (Docker Host)
├── Container: gordon-production
│   └── Live trading bot
├── Container: gordon-sandbox
│   └── Experimental strategies
├── Container: content-production
│   └── Live content generation
├── Container: content-sandbox
│   └── New AI tools testing
├── Container: leadgen-production
│   └── Active calling campaigns
├── Container: leadgen-sandbox
│   └── New outreach experiments
├── Container: milfred-core
│   └── Coordination layer
├── Container: research-lab
│   └── General experimentation
├── Container: tool-evaluator
│   └── Third-party software testing
└── Shared: data-volumes, networks
```

---

## Why Universal Sandboxing?

### Current Problems:
1. **No isolation** - Gordon crash could affect Content Agent
2. **No versioning** - Can't rollback agent configurations
3. **Hard to test** - Experiments risk production systems
4. **Messy dependencies** - Python packages conflict
5. **Difficult backups** - Can't snapshot entire agent state

### With Universal Sandboxing:
1. ✅ **Complete isolation** - Container crash = container only
2. ✅ **Version control** - Docker images versioned
3. ✅ **Safe testing** - Sandbox containers for experiments
4. ✅ **Clean dependencies** - Each container has own packages
5. ✅ **Easy backups** - Snapshot entire containers

---

## Architecture

### Docker Compose Structure

```yaml
# docker-compose.yml
version: '3.8'

services:
  # PRODUCTION AGENTS
  gordon-production:
    build: ./agents/gordon
    container_name: gordon-prod
    environment:
      - MODE=production
      - CAPITAL=3247
    volumes:
      - gordon-data:/data
      - ./credentials:/credentials:ro
    networks:
      - alexcorp-prod
    restart: unless-stopped
    
  content-production:
    build: ./agents/content
    container_name: content-prod
    environment:
      - MODE=production
    volumes:
      - content-data:/data
      - ./assets:/assets:ro
    networks:
      - alexcorp-prod
    restart: unless-stopped
    
  leadgen-production:
    build: ./agents/leadgen
    container_name: leadgen-prod
    environment:
      - MODE=production
    networks:
      - alexcorp-prod
    restart: unless-stopped
    
  milfred-core:
    build: ./agents/milfred
    container_name: milfred-core
    environment:
      - ROLE=chief-of-staff
    volumes:
      - memory-data:/memory
      - ./docs:/docs:ro
    networks:
      - alexcorp-prod
      - alexcorp-sandbox  # Bridge between prod and sandbox
    restart: unless-stopped
    
  # SANDBOX ENVIRONMENTS
  gordon-sandbox:
    build: ./agents/gordon
    container_name: gordon-sandbox
    environment:
      - MODE=sandbox
      - CAPITAL=1000  # Limited sandbox capital
    volumes:
      - gordon-sandbox-data:/data
    networks:
      - alexcorp-sandbox
    profiles:
      - sandbox  # Only start when explicitly requested
      
  content-sandbox:
    build: ./agents/content
    container_name: content-sandbox
    environment:
      - MODE=sandbox
      - DRY_RUN=true  # Don't actually post
    volumes:
      - content-sandbox-data:/data
    networks:
      - alexcorp-sandbox
    profiles:
      - sandbox
      
  research-lab:
    build: ./sandbox/base
    container_name: research-lab
    volumes:
      - research-data:/workspace
      - ./experiments:/experiments
    networks:
      - alexcorp-sandbox
    profiles:
      - sandbox
      
  tool-evaluator:
    build: ./sandbox/secure
    container_name: tool-eval
    security_opt:
      - no-new-privileges:true
    cap_drop:
      - ALL
    networks:
      - isolated  # No network access for security
    profiles:
      - security

# SHARED INFRASTRUCTURE
  redis:
    image: redis:alpine
    container_name: alexcorp-redis
    volumes:
      - redis-data:/data
    networks:
      - alexcorp-prod
      - alexcorp-sandbox
      
  postgres:
    image: postgres:15-alpine
    container_name: alexcorp-db
    environment:
      POSTGRES_DB: alexcorp
      POSTGRES_USER: alex
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes:
      - postgres-data:/var/lib/postgresql/data
    networks:
      - alexcorp-prod
      - alexcorp-sandbox

volumes:
  gordon-data:
  gordon-sandbox-data:
  content-data:
  content-sandbox-data:
  memory-data:
  research-data:
  redis-data:
  postgres-data:

networks:
  alexcorp-prod:
    driver: bridge
  alexcorp-sandbox:
    driver: bridge
  isolated:
    driver: bridge
    internal: true  # No external access
```

---

## How It Works

### Production Mode (Default)
```bash
# Start all production agents
docker-compose up -d

# Result:
- Gordon trades with real money
- Content Agent posts real content
- Lead Gen makes real calls
- Everything isolated but operational
```

### Sandbox Mode (Experiments)
```bash
# Start sandbox environments
docker-compose --profile sandbox up -d

# Result:
- Gordon trades with paper money (test strategies)
- Content Agent generates but doesn't post
- Research lab available for experiments
- Complete isolation from production
```

### Development Mode (Testing)
```bash
# Start specific agent in dev mode
docker-compose -f docker-compose.yml -f docker-compose.dev.yml up gordon-sandbox

# Result:
- Live code reloading
- Debug mode enabled
- Volume mounts for development
```

---

## Benefits by Agent

### For Gordon (Trading):
**Production Container:**
- Live trading with real money
- Direct Binance API access
- Telegram alerts active
- Health monitoring

**Sandbox Container:**
- Paper trading (no real money)
- Test new strategies
- Historical backtesting
- Experiment with indicators

### For Content Agent:
**Production Container:**
- Posts real content to Instagram/TikTok
- Live MYLORA model access
- Active scheduling

**Sandbox Container:**
- Generates content but doesn't post
- Test new prompts/styles
- Experiment with AI models
- Preview before production

### For Lead Gen:
**Production Container:**
- Makes real calls
- Live CRM integration
- Active campaigns

**Sandbox Container:**
- Test call scripts
- Experiment with approaches
- Dry-run mode

### For Milfred (Chief of Staff):
**Core Container:**
- Coordinates all agents
- Access to both prod and sandbox
- Memory management
- Inter-agent communication

---

## Use Cases

### 1. Test New Trading Strategy
```bash
# Start sandbox Gordon
docker-compose up gordon-sandbox

# Test for 1 week with paper money
# Review results with Alex
# If approved:
docker-compose stop gordon-sandbox
docker-compose restart gordon-production
# (Strategy deployed to production)
```

### 2. Evaluate New AI Tool
```bash
# Start secure evaluator
docker-compose --profile security up tool-evaluator

# Download and test suspicious tool
# If safe:
docker commit tool-evaluator new-tool:safe
# If malicious:
docker-compose down tool-evaluator
# (Container destroyed, no harm done)
```

### 3. Content Experiment
```bash
# Start content sandbox
docker-compose up content-sandbox

# Generate 50 test images
# Review with Alex
# If approved:
docker cp content-sandbox:/generated ./approved
docker-compose restart content-production
# (Content goes live)
```

### 4. Backup Everything
```bash
# Snapshot entire system
docker-compose exec gordon-production tar czf /backup/gordon-$(date +%Y%m%d).tar.gz /data
docker-compose exec content-production tar czf /backup/content-$(date +%Y%m%d).tar.gz /data

# Or use volume backups
docker run --rm -v alexcorp_gordon-data:/data -v $(pwd)/backups:/backup alpine tar czf /backup/gordon-backup.tar.gz /data
```

### 5. Version Control
```bash
# Tag current production
docker tag gordon-production:latest gordon-production:v1.2.3

# Make changes, test in sandbox
# If breaks:
docker-compose stop gordon-production
docker tag gordon-production:v1.2.3 gordon-production:latest
docker-compose up gordon-production
# (Rollback complete)
```

---

## Implementation Plan

### Phase 1: Foundation (2 hours)
1. Install Docker Desktop on Mac Mini
2. Create base directory structure
3. Set up docker-compose.yml
4. Configure networks and volumes

### Phase 2: Migrate Gordon (2 hours)
1. Create gordon-production Dockerfile
2. Migrate current Gordon code
3. Test in container
4. Start production container

### Phase 3: Migrate Other Agents (4 hours)
1. Content Agent container
2. Lead Gen container
3. Milfred core container
4. Test all together

### Phase 4: Sandbox Setup (2 hours)
1. Create gordon-sandbox
2. Create content-sandbox
3. Create research-lab
4. Create tool-evaluator
5. Test sandbox isolation

### Phase 5: Production Switch (1 hour)
1. Stop bare-metal agents
2. Start containerized agents
3. Verify everything works
4. Monitor for issues

**Total: ~11 hours** (can be done incrementally)

---

## Resource Requirements

### Mac Mini Capacity:
- **RAM:** 24GB total
- **Containers:** 8-10 running simultaneously
- **Per container:** ~500MB-2GB RAM
- **Total container usage:** ~8-12GB
- **Remaining for MacOS:** 12-16GB ✅

### Storage:
- **Base images:** ~5GB
- **Container layers:** ~10GB
- **Data volumes:** ~20GB
- **Total:** ~35GB (of available space) ✅

---

## Security Benefits

### Container Isolation:
```
Gordon Container
├── Can access: Binance API, Telegram, local data
├── Cannot access: Content Agent files, system files
└── If compromised: Gordon only, isolated

Content Container
├── Can access: Replicate, Instagram APIs, image assets
├── Cannot access: Gordon trading, sensitive credentials
└── If compromised: Content only, isolated
```

### Network Isolation:
```
Production Network
├── Gordon ↔ Binance API
├── Content ↔ Instagram API
└── All can talk to Milfred

Sandbox Network
├── Sandbox Gordon ↔ Paper trading API
├── Sandbox Content ↔ No external posting
└── Isolated from production

Isolated Network (Tool Evaluator)
├── NO external network access
├── Can only access mounted volumes
└── Maximum security for unknown tools
```

---

## Cost

| Item | Cost |
|------|------|
| Docker Desktop | FREE (personal use) |
| Base images | FREE |
| Mac Mini resources | Already owned |
| **Total** | **$0** |

---

## Maintenance

### Daily (Automated):
- Container health checks
- Log rotation
- Backup verification

### Weekly:
- Review sandbox experiments
- Clean up unused images
- Update base images

### Monthly:
- Security updates
- Performance review
- Capacity planning

---

## Success Metrics

| Metric | Target |
|--------|--------|
| Agent uptime | >99% |
| Sandbox experiments/week | 2-3 |
| Rollback events | <1/month |
| Security incidents | 0 |
| Deployment time | <5 minutes |

---

## Decision Needed

**Do you want me to:**

**A) Start implementation now?**
- Begin with Phase 1 (Docker setup)
- Migrate agents one by one
- Keep current system running during migration

**B) Add to parking lot for later?**
- Document the plan
- Implement after higher priorities
- Use current system for now

**C) Start with just one agent?**
- Sandbox Gordon first as pilot
- Test the concept
- Expand if successful

**My recommendation: C (Start with Gordon sandbox as pilot)**
- Low risk
- Test the concept
- Prove value
- Then migrate everything

---

*Universal sandboxing concept updated*  
*Scope: ALL agents, ALL projects*  
*Ready for implementation decision*
