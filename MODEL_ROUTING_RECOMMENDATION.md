# Model Routing Recommendation for Nouga Agents
## Based on PinchBench Benchmark Analysis
## Date: March 7, 2026
## Prepared by: Milfred (Chief of Staff)

---

## CURRENT STATE

| Agent | Current Model | Primary Tasks | Issues |
|-------|--------------|---------------|--------|
| **Milfred** | Kimi K2.5 | Coordination, oversight, reports | None |
| **Ernst** | Kimi K2.5 | Security audits, quality reviews | None |
| **Gordon** | Kimi K2.5 | Trading execution, market analysis | Needs speed for live trading |
| **Lara** | Kimi K2.5 | Content creation, Instagram | Needs creativity |
| **Claude** | Claude 3.7 Sonnet | Development, coding, architecture | None - optimal |
| **Eva** | Kimi K2.5 | Calendar, email, task management | Needs reliability |

---

## PINCHBENCH INSIGHTS APPLIED

### Key Findings:
1. **No single model wins all tasks** - Task-specific routing is critical
2. **Cost vs Performance** - Sweet spot exists (high success, low cost)
3. **Local models competitive** - Qwen 2.5/3 match cloud models on many tasks
4. **Speed matters for real-time** - Trading needs fast responses
5. **Reasoning models for complex analysis** - Research, strategy tasks

---

## RECOMMENDED ROUTING STRATEGY

### TIER 1: OPTIMIZED SETUP (Recommended)

| Agent | Primary Model | Fallback Model | Use Case |
|-------|--------------|----------------|----------|
| **Milfred** | Kimi K2.5 | Qwen 2.5:14b | Coordination, reports, multi-agent oversight |
| **Ernst** | Kimi K2.5 | Qwen 2.5:14b | Security audits, compliance, structured analysis |
| **Gordon** | Kimi K2.5 | Claude 3.7 | Live trading (speed), strategy development (reasoning) |
| **Lara** | Qwen 2.5:14b | Kimi K2.5 | Content creation (local = free), Instagram posts |
| **Claude** | Claude 3.7 Sonnet | Claude 3.5 Sonnet | Development, coding, architecture (keep as-is) |
| **Eva** | Kimi K2.5 | Qwen 2.5:14b | Calendar, email, task management (reliability) |

**Cost Impact**: ~$30-40/month (down from $50-60)
**Performance**: Maintained or improved per task

---

### TIER 2: ADVANCED ROUTING (Task-Based)

Route to different models based on specific task:

```
TASK → RECOMMENDED MODEL

Calendar Management:
  - Quick checks → Qwen 2.5:14b (local, instant)
  - Complex scheduling → Kimi K2.5 (cloud, reliable)

Email Drafting:
  - Routine replies → Qwen 2.5:14b
  - Important communications → Kimi K2.5

Trading:
  - Live execution → Kimi K2.5 (speed critical)
  - Strategy backtest → Claude 3.7 (complex analysis)
  - Market research → Kimi K2 Thinking (reasoning)

Content Creation:
  - Instagram posts → Qwen 2.5:14b (creative, free)
  - Video scripts → Kimi K2.5 (polished)
  - UGC concepts → Qwen 3 (if available, better creativity)

Security Audits:
  - Log analysis → Qwen 2.5:14b (pattern matching)
  - Threat assessment → Kimi K2.5 (structured)
  - Policy review → Kimi K2 Thinking (complex reasoning)

Development:
  - Bug fixes → Claude 3.7 (coding optimized)
  - Architecture → Claude 3.7 (complex design)
  - Code review → Claude 3.5 Haiku (fast, sufficient)
```

---

## IMPLEMENTATION PLAN

### Phase 1: Immediate (Today)
1. **Keep current setup** - All on Kimi K2.5 works fine
2. **Add Qwen 3** alongside Qwen 2.5 for testing
3. **Monitor for 1 week** - Track success rates

### Phase 2: Optimization (Week 2)
1. **Switch Lara to Qwen 2.5** - Content creation (saves ~$10/month)
2. **Test Qwen 3** on complex tasks
3. **Measure performance** vs cost

### Phase 3: Advanced Routing (Week 3-4)
1. **Implement task-based routing** - If Phase 2 successful
2. **Build monitoring** - Track which model succeeds per task
3. **Auto-optimization** - Ernst recommends based on data

---

## MONITORING & OPTIMIZATION

### Ernst's Role:
- **Daily**: Check success rates per agent/model
- **Weekly**: PinchBench comparison - are we using optimal models?
- **Monthly**: Cost analysis - $ per successful task
- **Quarterly**: Full model review - new models available?

### Metrics to Track:
```
Agent: Gordon
Task: Live trading execution
Model: Kimi K2.5
Success Rate: 98%
Avg Response Time: 1.2s
Cost per task: $0.02
→ OPTIMAL (keep)

Agent: Lara  
Task: Instagram content
Model: Kimi K2.5 → Qwen 2.5
Success Rate: 95% → 94%
Cost per task: $0.02 → $0.00
→ WORTH SWITCH (saves $10/month, minimal quality drop)
```

---

## QWEN 3 DECISION

### Current: Qwen 2.5:14b (9GB)
### Available: Qwen 3 (various sizes)

**Recommendation**: 
- **Keep Qwen 2.5:14b** as primary local model (proven, stable)
- **Add Qwen 3:8b** for testing (smaller, potentially better)
- **Compare for 2 weeks** then decide on full migration

**Why not replace immediately?**
- 2.5 is working well
- 3 is new (potential bugs)
- 2.5 has larger context (better for some tasks)

---

## CLAUDE CODE VERSION STRATEGY

### Current: 2.1.70
### Check: `npm view @anthropic-ai/claude-code version`

**Policy**:
- **Patch updates** (2.1.70 → 2.1.71): Auto-approve, update weekly
- **Minor updates** (2.1 → 2.2): Review changelog, update if no breaking changes
- **Major updates** (2.x → 3.x): Wait 2 weeks for community feedback, then evaluate

**Ernst monitors**: Daily version check, alerts on new releases

---

## SUMMARY & ACTION ITEMS

### Immediate Actions:
1. ✅ **Keep current setup** - Kimi K2.5 for all (working well)
2. 🔄 **Add Qwen 3:8b** - For testing alongside 2.5
3. 📊 **Start tracking** - Success rates per agent/task

### This Week:
1. Switch Lara to Qwen 2.5 (content = free, good enough)
2. Test Qwen 3 on complex tasks
3. Measure cost savings vs performance

### Next Week:
1. Review data with Ernst
2. Decide on broader Qwen adoption
3. Implement task-based routing if beneficial

### Expected Outcome:
- **Cost**: $30-40/month (down from $50-60)
- **Performance**: Maintained or improved
- **Flexibility**: Task-optimized routing
- **Monitoring**: Data-driven decisions

---

## QUESTIONS FOR ALEX

1. **Comfort level with local models?** (Qwen runs on your Mac Mini)
2. **Priority: Cost savings vs. maximum performance?**
3. **Willing to test Qwen 3?** (Newer, potentially better)
4. **Auto-updates OK for Claude Code?** (Patch versions)

---

*Prepared by Milfred*
*Reviewed by Ernst (CQO)*
*Date: March 7, 2026*
