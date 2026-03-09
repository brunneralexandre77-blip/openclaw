# Canton Fair Workflow - Quick Reference

## 🔗 Links
- **Workflow URL:** https://alexbrunner.app.n8n.cloud/workflow/Zun2bw7wTjRusDfJ
- **Webhook URL:** https://alexbrunner.app.n8n.cloud/webhook/canton-lead

## 📊 Airtable
- **Base:** Milfred (appo25I8jUXtrfMh1)
- **Products Testing:** tblWXnM5yIF4d7C4q
- **Canton Fair Leads:** tbleC3uv2ep5VguBv

## ⚙️ Workflow Automation

### Script Generation (Manual Trigger)
1. Fetches products from Airtable
2. Generates 60s video script with AI (Claude)
3. Creates voice-over text for ElevenLabs
4. Updates Airtable with script + metadata
5. Creates lead placeholder
6. Emails notification to alex@brunner.com

### Lead Capture (Webhook)
1. Receives POST from landing page
2. Saves lead to Airtable
3. Sends follow-up email
4. Returns success response

## 🎙️ Voice Settings (ElevenLabs)
- **Voice:** Chris
- **Stability:** 0.4
- **Similarity Boost:** 0.8
- **Style:** 0.5
- **Speaker Boost:** Enabled

## 📧 Email Configuration
- **From:** milfredagent@gmail.com
- **Notifications to:** alex@brunner.com
- **Follow-ups to:** Lead's email

## 🔌 Webhook POST Format
```json
{
  "company": "Company Name",
  "name": "Contact Name", 
  "email": "email@example.com",
  "phone": "+1234567890",
  "product": "Product Name"
}
```

## ⚡ Quick Actions

**Activate Workflow:**
```bash
curl -X PATCH "https://alexbrunner.app.n8n.cloud/api/v1/workflows/Zun2bw7wTjRusDfJ" \
  -H "X-N8N-API-KEY: YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"active": true}'
```

**Test Webhook:**
```bash
curl -X POST "https://alexbrunner.app.n8n.cloud/webhook/canton-lead" \
  -H "Content-Type: application/json" \
  -d '{
    "company": "Test Co",
    "name": "John Doe",
    "email": "john@test.com",
    "phone": "+1234567890",
    "product": "Test Product"
  }'
```

## ✅ Checklist

- [ ] Configure Anthropic API credential in N8N
- [ ] Test script generation with sample product
- [ ] Test webhook with sample POST
- [ ] Verify Airtable updates
- [ ] Check email delivery
- [ ] Activate workflow
- [ ] Integrate webhook with landing page

## 🎬 Video Creation Process

1. Get script from Airtable/email
2. Source stock footage for scenes
3. Generate voice with ElevenLabs (use "Voice Over" field)
4. Edit video (footage + voice + text overlays)
5. Upload to hosting
6. Create landing page with lead form
7. Point form POST to webhook URL
