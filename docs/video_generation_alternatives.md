# UGC Video Generation Solutions - From OpenClaw Guide
## Discovered Feb 20, 2026

## Current Blockers
- Hedra API: Fails silently with image uploads
- Kling API: Error 500/401, not working
- Replicate: Working but lower quality (user confirmed insufficient)

## New Options to Try (From Guide)

### 1. HeyGen API
- Purpose: AI avatar/talking head generation
- Best for: Professional talking-head UGC videos
- Status: Need to check credentials/setup

### 2. Synthesia API
- Purpose: AI avatar generation
- Best for: Professional video presentations
- Status: Need to check credentials/setup

### 3. D-ID API
- Purpose: Talking head/avatar generation
- Best for: Quick avatar videos from images
- Status: Need to check credentials/setup

### 4. OpenAI Sora API
- Purpose: Text-to-video generation (cinematic/stylized)
- Best for: Custom video clips from text descriptions
- Status: Need API key

### 5. Google Veo 3.1 API
- Purpose: Text-to-video (photorealistic)
- Best for: Realistic scene generation
- Status: Need API key

### 6. Captions AI
- Purpose: Avatar + video generation
- Best for: Social media content
- Status: Need to check

### 7. Runway ML API
- Purpose: Video generation/editing
- Best for: B-roll and creative video
- Status: Need to check credentials

## Recommended Workflow (From Guide)
1. Generate MYLARA image (Replicate) - WORKING ✓
2. Upload to avatar platform (HeyGen/D-ID/Synthesia)
3. Add voiceover (ElevenLabs API)
4. Generate talking-head video
5. Download and email

## Next Steps
Check which of these APIs we have credentials for and test the most promising one.
