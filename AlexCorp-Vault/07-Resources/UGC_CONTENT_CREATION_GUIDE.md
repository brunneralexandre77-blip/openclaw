# Complete UGC Content Creation Guide
## Source: OpenClaw Guide by ScaleUP Media | 2026 Edition
## Saved: Feb 20, 2026

## 1. What is UGC Content & Why Automate It?

User-Generated Content (UGC) has become the highest-converting ad format on social media.

### Business Case: Traditional vs AI UGC
| Metric | Traditional | AI UGC |
|--------|-------------|--------|
| Cost per video | $200-500 per creator | $2-10 with AI |
| Turnaround | 1-2 weeks | 10-30 minutes |
| Volume capacity | 5-10 per week | 50-100+ per day |
| A/B testing | Expensive reshoots | Instant variations |
| Consistency | Variable by creator | Brand-controlled |

## 2. The OpenClaw UGC Stack

### Core Components
| Component | Purpose & Recommended Tools |
|-----------|----------------------------|
| Orchestration | OpenClaw — workflow automation, model routing, API chaining |
| Script Generation | Claude (Haiku for drafts, Sonnet for polish) or GPT-4o |
| Voice Generation | ElevenLabs, PlayHT, or OpenAI TTS |
| Avatar/Talking Head | HeyGen, Synthesia, D-ID, Captions AI, OpenAI Sora, Google Veo 3.1 |
| B-Roll & Images | Pexels API, Unsplash, Runway ML, Midjourney |
| AI Video Generation | OpenAI Sora (cinematic), Google Veo 3.1 (photorealistic) |
| Video Assembly | FFmpeg, Remotion, or Creatomate API |
| Captions/Subtitles | Whisper API or AssemblyAI |
| Publishing | Social media APIs via OpenClaw |

### Cost Optimization
- Route 85% of script generation through Haiku ($0.25/1M tokens)
- Reserve Sonnet ($3/1M tokens) only for final polish
- **Reduces LLM costs by 90%+**

## 3. Model Routing Configuration

| Task | Model | Rationale |
|------|-------|-----------|
| Hook generation | Haiku | Fast, cheap, high volume for A/B testing |
| Script first drafts | Haiku | Generates solid structure at minimal cost |
| Script final polish | Sonnet | Better tone matching and emotional nuance |
| CTA optimization | Haiku | Simple pattern, Haiku handles it well |
| Brand voice matching | Sonnet | Requires nuance and consistency |
| Thumbnail copy | Haiku | Short-form, iterative testing |

## 4. The Automated UGC Workflow

### Phase 1: Brand Brief Intake
Required fields:
- Brand name
- Product details
- Target audience
- Key selling points
- Desired tone
- Platform destination
- Compliance requirements

### Phase 2: Script Generation Structure
1. **Hook (0-3 sec)**: Pattern-interrupt to stop the scroll
2. **Problem (3-8 sec)**: Identify pain point
3. **Discovery (8-15 sec)**: Introduce product
4. **Experience (15-35 sec)**: Personal experience and results
5. **Proof (35-45 sec)**: Before/after, stats, social proof
6. **CTA (45-60 sec)**: Clear call to action with urgency

**Pro Tip**: Generate 5-10 hook variations per video. Hook determines 80% of performance.

### Phase 3: Voice Generation Guidelines
- **Female 20-30s**: Beauty, wellness, fashion, lifestyle
- **Male 25-35**: Tech, fitness, finance, SaaS
- **Energetic/Upbeat**: Food, entertainment, impulse-buy
- **Calm/Authoritative**: Health, education, premium products

### Phase 4: Avatar Best Practices
- Match target demographic (age, appearance, energy)
- Rotate between 3-5 avatars to simulate multiple creators
- Use casual settings (bedroom, kitchen, not studios)
- Enable subtle head movements and hand gestures
- Use warm, soft film-style lighting

### Phase 5: B-Roll Automation
Parse script for visual cues and auto-generate:
- **Problem**: Relatable frustration shots
- **Discovery**: Unboxing, first-look reactions
- **Usage**: Application shots, hands-on demos
- **Results**: Before/after comparisons
- **Social Proof**: Review screenshots, ratings
- **CTA**: Product hero shot, discount code overlay

**Timeline**: Alternate between avatar (60%) and b-roll (40%)

## 5. Prompt Engineering for UGC Scripts

### System Prompt Elements
- **Role Definition**: "Relatable social media creator who genuinely loves discovering products"
- **Format Constraints**: Exact output structure with sections
- **Tone Anchors**: 2-3 example phrases capturing desired voice
- **Anti-Patterns**: Corporate language, superlatives, medical claims
- **Platform Rules**: Character limits, hashtag requirements, disclosure language

### Hook Templates That Convert
1. **The Interruption**: "Okay wait, I need to tell you about this before it sells out again."
2. **The Question**: "Why did nobody tell me about this sooner?"
3. **The Controversy**: "I know this is gonna be controversial but I don't care."
4. **The Story**: "So my dermatologist just told me something that changed everything."
5. **The Result**: "This is my skin after 2 weeks. I'm actually shook."
6. **The List**: "Three things I wish I knew before buying [product category]."

**Strategy**: Generate 10 hook variations, deploy as separate videos, track 3-second view rate, kill anything under 40%.

## 6. Voice Cloning Workflow
1. Record/source 1-5 minutes of clean sample audio
2. Upload to ElevenLabs and create custom voice profile
3. Store voice ID in OpenClaw configuration
4. Map voice IDs to brand profiles for consistency

## 7. Avatar Selection & Management

### Avatar Library Organization
- Mix ages, ethnicities, presentation styles
- Casual home environments (never studios)
- Neutral, relatable clothing
- Match energy to product type
- Cycle through 3-5 avatars per brand per month

## 8. B-Roll & Visual Assembly

### Visual Category Mapping
| Script Segment | Visual Category |
|---------------|-----------------|
| Problem statement | Relatable frustration shots |
| Product discovery | Unboxing, package arrival |
| Product usage | Application shots, demos |
| Results/proof | Before/after comparisons |
| Social proof | Review screenshots, comments |
| CTA | Product hero shot, discount code |

## 9. Auto-Captioning Specifications
- **Font**: Bold, chunky sans-serif (Montserrat Bold, Impact)
- **Position**: Center-bottom third of frame
- **Animation**: Word-by-word pop-in or highlight-as-spoken
- **Color**: White text with black stroke or brand colors
- **Size**: Large enough for mobile (minimum 48px equivalent)

## 10. Publishing Platform Specs

| Platform | Specs & Considerations |
|----------|------------------------|
| TikTok | 9:16, up to 10 min, #ad required |
| Instagram Reels | 9:16, up to 90 sec, schedule via Graph API |
| YouTube Shorts | 9:16, up to 60 sec, YouTube Data API v3 |
| Facebook Reels | 9:16, up to 90 sec, same Graph API as Instagram |

## 11. Cost Optimization

### 85/15 Model Routing Strategy
- **85% Haiku**: First drafts, hooks, captions, metadata
- **15% Sonnet**: Final polish, tone calibration, compliance

### Monthly Cost Breakdown
| Volume | Without Routing | With 85/15 Routing |
|--------|-----------------|-------------------|
| 10 videos/day | $150-300/mo | $15-30/mo |
| 50 videos/day | $750-1,500/mo | $75-150/mo |
| 100 videos/day | $1,500-3,000/mo | $100-200/mo |

**Result: 97% cost reduction with proper routing**

## 12. Quality Assurance Automation
- Script compliance: AI-powered brand guideline checks
- Audio quality: Volume normalization, artifact detection
- Visual quality: Frame-by-frame rendering glitch detection
- Duration check: Target length within 5-second tolerance
- Caption accuracy: Cross-reference against original script

## 13. Real-World Brand Playbooks

### Playbook A: DTC Beauty/Skincare
- Avatar: Female 22-32, casual home, natural makeup
- Voice: Warm, slightly excited, conversational
- Hook: "Before/after" or "dermatologist told me"
- B-Roll: Close-up application, skin texture, mirror selfie
- Duration: 30-45 seconds
- Volume: 3-5 variations per product per week

### Playbook B: SaaS/Tech Product
- Avatar: Male or female 25-40, home office
- Voice: Confident, efficient, slightly impressed
- Hook: "Problem I just solved" or "this tool replaced 5 others"
- B-Roll: Screen recordings, UI demos
- Duration: 45-60 seconds
- Volume: 2-3 variations per feature per week

### Playbook C: Food/Restaurant
- Avatar: Energetic 20-35, kitchen or dining
- Voice: Enthusiastic, foodie energy, fast-paced
- Hook: "You HAVE to try this" or "I found the best [food]"
- B-Roll: Food close-ups, plating shots, ambiance
- Duration: 15-30 seconds
- Volume: 5-10 variations per menu item

## Current Status for Alex's Projects

### Working Solutions
- ✅ Replicate (MYLARA LoRA image generation)
- ✅ Hedra API setup (but image upload failing)
- ✅ ElevenLabs voice (working with Vapi)

### Blocked/Failed
- ❌ Hedra video generation (silent API failures)
- ❌ Kling AI (Error 500/401)
- ❌ Replicate video quality (insufficient per user)

### To Try (Per This Guide)
- ⏳ HeyGen API
- ⏳ Synthesia API
- ⏳ D-ID API
- ⏳ OpenAI Sora
- ⏳ Google Veo 3.1
- ⏳ Captions AI

## Next Actions
1. Test HeyGen/D-ID/Synthesia APIs for MYLARA video generation
2. Set up proper model routing (Haiku 85%/Sonnet 15%)
3. Create brand playbook for MYLARA content
4. Implement automated QA checks

---
**Document Status**: Active reference for Content Creation Agent
**Last Updated**: Feb 20, 2026
