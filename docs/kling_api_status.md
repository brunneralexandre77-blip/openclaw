# Kling AI API Documentation - Feb 20, 2026

## API Credentials
- API Key: AdKmbLMtPt9g3JABy3FyKYyC3Qp39DQF
- Base URL: https://api.klingai.com
- Status: UNSTABLE (Error 500/401 on Feb 20, 2026)

## Endpoints Tested

### 1. Image Upload (v1)
- URL: POST /v1/images/upload
- Result: ❌ Error 500
- Note: Server error, endpoint may be deprecated

### 2. Image2Video (v1)
- URL: POST /v1/images/image2video
- Format: Base64 encoded image
- Result: ❌ Error 500
- Note: Server error

### 3. Text2Video (v1)
- URL: POST /v1/videos/text2video
- Result: ❌ Error 401 (Auth failed)
- Note: Authentication issue

## Historical Status
- Feb 19, 2026: API worked but videos had NO AUDIO
- Feb 20, 2026: API returning errors (500/401)

## Alternative Workflows
1. Hedra API (has issues with image uploads)
2. Replicate (lower quality but working)
3. Manual generation via web UI

## Recommendation
Do not rely on Kling AI API for automation until stability improves.
