# Canton Fair Product Testing Automation - N8N Workflow

## ✅ Workflow Created Successfully

**Workflow ID:** `Zun2bw7wTjRusDfJ`  
**Workflow Name:** Canton Fair Product Testing Automation  
**Instance:** https://alexbrunner.app.n8n.cloud  
**Direct Link:** https://alexbrunner.app.n8n.cloud/workflow/Zun2bw7wTjRusDfJ

---

## 🎯 Workflow Overview

This workflow automates the entire Canton Fair product testing pipeline from script generation to lead capture and follow-up.

### Two Main Flows:

#### 1️⃣ **Product Script Generation Flow** (Manual Trigger)
Generates AI-powered video scripts for products in the testing phase.

#### 2️⃣ **Lead Capture Flow** (Webhook Trigger)
Captures leads from video landing pages and sends automated follow-ups.

---

## 📋 Workflow Components

### Flow 1: Product Script Generation

**Nodes:**
1. **Manual Trigger - Script Gen** → Start the workflow manually
2. **Get Products** → Fetch products from Airtable "Products Testing" table (limit: 5)
3. **Prepare AI Prompt** → Extract product info and create AI prompt
4. **Generate Script (AI)** → Use Claude 3.5 Sonnet to generate 60-second video script
5. **Process Script** → Extract voice-over text and prepare metadata
6. **Update Product Record** → Write script back to Airtable Products Testing table
7. **Create Lead Entry** → Create placeholder entry in Canton Fair Leads table
8. **Send Email Notification** → Email Alex with the generated script and voice-over text

**Airtable Tables Used:**
- **Products Testing** (tblWXnM5yIF4d7C4q) - READ & UPDATE
  - Fields updated: `Script`, `Voice Over`, `Status`
- **Canton Fair Leads** (tbleC3uv2ep5VguBv) - CREATE
  - Fields: `Company`, `Product`, `Source`, `Status`, `Notes`

### Flow 2: Lead Capture

**Nodes:**
9. **Webhook - Lead Capture** → Receives POST requests at `/canton-lead`
10. **Save Lead to Airtable** → Creates lead record in Canton Fair Leads table
11. **Send Follow-up Email** → Automated thank-you email to the lead
12. **Webhook Response** → Returns success JSON response

**Webhook URL:**  
`https://alexbrunner.app.n8n.cloud/webhook/canton-lead`

**Expected POST Data:**
```json
{
  "company": "Company Name",
  "name": "Contact Name",
  "email": "email@example.com",
  "phone": "+1234567890",
  "product": "Product Name"
}
```

---

## 🔧 Configuration Details

### AI Script Generation
- **Model:** Claude 3.5 Sonnet (via Anthropic API)
- **Max Tokens:** 1024
- **Script Requirements:**
  - 60-second duration
  - Hook in first 3 seconds
  - 3 main benefits highlighted
  - Clear call-to-action
  - Canton Fair context
  - Scene descriptions + voice-over text

### Voice Metadata
- **Provider:** ElevenLabs
- **Voice:** Chris (charming, conversational)
- **Settings:** Stability 0.4, Similarity 0.8, Style 0.5, Speaker Boost enabled

### Email Notifications
- **From:** milfredagent@gmail.com
- **Script notifications to:** alex@brunner.com
- **Lead follow-ups to:** Lead's email address

---

## 🔐 Credentials Connected

The workflow uses these pre-configured credentials:

1. **Airtable Personal Access Token** (ID: kxjfUjBq0KpRaCUF)
   - Access to Milfred base (appo25I8jUXtrfMh1)
   - Tables: Products Testing, Canton Fair Leads

2. **Gmail OAuth2** (ID: gmail-oauth)
   - Account: milfredagent@gmail.com
   - For sending notifications and follow-up emails

3. **Anthropic API** (via HTTP Header Auth)
   - For Claude 3.5 Sonnet script generation

---

## 🚀 How to Use

### Generate Product Scripts:

1. Navigate to the workflow in N8N dashboard
2. Click **"Execute Workflow"** on the Manual Trigger node
3. The workflow will:
   - Fetch up to 5 products from Airtable with pending status
   - Generate scripts using AI for each product
   - Update Airtable with generated scripts
   - Create lead placeholders
   - Email notifications to Alex

### Capture Leads from Videos:

Embed a form on your video landing page that sends POST requests to:
```
https://alexbrunner.app.n8n.cloud/webhook/canton-lead
```

The workflow will automatically:
- Save the lead to Airtable
- Send a follow-up email
- Return a success response

---

## 📊 Airtable Structure

### Products Testing Table (tblWXnM5yIF4d7C4q)
**Fields the workflow interacts with:**
- `Name` or `Product Name` (read)
- `Description` (read)
- `Script` (write)
- `Voice Over` (write)
- `Status` (write)

### Canton Fair Leads Table (tbleC3uv2ep5VguBv)
**Fields the workflow writes:**
- `Company`
- `Contact`
- `Email`
- `Phone`
- `Product`
- `Source`
- `Status`
- `Notes`

---

## 🎬 Video Creation Workflow (Manual Process)

After the workflow generates scripts:

1. **Review script** in Airtable or email notification
2. **Prepare stock footage** based on scene descriptions
3. **Generate voice-over** using ElevenLabs:
   - Voice: Chris
   - Copy "Voice Over" text from Airtable
   - Paste into ElevenLabs
   - Download audio file
4. **Create video** using your preferred video editor
5. **Upload video** to hosting platform
6. **Create landing page** with lead capture form
7. **Configure form** to POST to webhook URL

---

## ⚡ Next Steps

1. **Test the workflow:**
   - Add test products to Airtable Products Testing table
   - Run the manual trigger
   - Check email for script notification

2. **Test lead capture:**
   - Send a test POST request to the webhook
   - Verify lead appears in Airtable
   - Check follow-up email delivery

3. **Activate the workflow:**
   - In N8N, toggle the workflow to "Active"
   - This enables the webhook for production use

4. **Configure Anthropic API credentials:**
   - The workflow needs Anthropic API key configured in N8N
   - Create HTTP Header Auth credential with:
     - Name: `x-api-key`
     - Value: `sk-ant-...` (your Anthropic API key)

---

## 🛠️ Troubleshooting

**Workflow not executing:**
- Ensure workflow is Active (toggle in N8N)
- Check that products exist in Airtable
- Verify Airtable credentials are valid

**Script generation fails:**
- Verify Anthropic API credential is configured
- Check API key has sufficient credits
- Review error logs in N8N execution history

**Emails not sending:**
- Verify Gmail OAuth2 credential is connected
- Check Gmail sending limits
- Ensure recipient email addresses are valid

**Webhook not responding:**
- Workflow must be Active for webhooks to work
- Verify POST data format matches expected structure
- Check webhook URL is correct

---

## 📝 Workflow Status

✅ **Created:** 2026-02-10  
✅ **Status:** Inactive (needs to be activated)  
✅ **Version:** 2  
✅ **Nodes:** 12 total (8 in script generation flow, 4 in lead capture flow)  

**Ready for testing and activation!**
