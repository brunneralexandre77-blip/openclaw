# RESTAURANT BOOKING PROCESS
## Executive Assistant - Standard Operating Procedure
### Last Updated: February 27, 2026

---

## 🎯 PURPOSE

Standardized process for booking restaurant reservations via AI voice calls using Vapi + Twilio + ElevenLabs.

---

## ✅ REQUIREMENTS CHECKLIST

Before booking, ensure:

- [ ] Restaurant phone number obtained
- [ ] Date and time confirmed with user
- [ ] Party size confirmed
- [ ] User's name and phone number available
- [ ] Vapi API credentials valid
- [ ] US Twilio phone number active (+1 415 360 0867)

---

## 📋 STEP-BY-STEP PROCESS

### Step 1: Gather Information

**Required Details:**
- Restaurant name
- Restaurant phone number (international format: +41 XX XXX XX XX)
- Date (e.g., "tonight", "tomorrow", "March 15")
- Time (e.g., "7:30 PM", "19:30")
- Party size (number of people)
- User's name
- User's phone number for callback

### Step 2: Use Correct Phone Number

**CRITICAL:** Always use the US Twilio number for international calls:

```
Phone Number ID: de0c5905-3b91-4c5e-bb3d-372d470ecf72
Number: +1 415 360 0867
Provider: Twilio (US)
```

**Why US number works better:**
- Higher connection success rate to Europe
- Better audio quality
- More reliable for international calls

### Step 3: Create Call Payload

**Assistant ID:** `fd8f9227-d6fa-4e21-a39e-aaba03154fe6` (German/English capable)

**Voice Settings:**
- Provider: 11labs
- Voice ID: chris
- Speed: 0.9 (slightly slower for clarity)

**First Message Template:**
```
"Hello, my name is [USER_NAME]. I would like to make a dinner reservation for [PARTY_SIZE] people for [DATE] at [TIME]. My phone number is [PHONE_NUMBER]. Is a table available?"
```

### Step 4: Execute Call

**API Endpoint:** `POST https://api.vapi.ai/call`

**Headers:**
```
Authorization: Bearer 48eb3502-e4b3-4a57-9817-3de31541adab
Content-Type: application/json
```

**Wait Time:** 4-5 minutes for full conversation

### Step 5: Verify Success

**Success Indicators:**
- Call duration > 60 seconds
- Transcript contains: "yes", "reserved", "booked", "confirmed", "table"
- Restaurant staff asked for and received name
- Clear confirmation given

**Failure Indicators:**
- Call duration < 30 seconds
- Connection dropped
- Restaurant couldn't hear clearly
- No confirmation obtained

### Step 6: Send Confirmations

**Always send to:**
1. ✅ Telegram (immediate)
2. ✅ Email (detailed confirmation)

**Include in confirmation:**
- Restaurant name and address
- Date, time, party size
- Confirmation status
- Call transcript
- Recording link
- Direct phone number for changes

---

## 🗂️ FILE LOCATIONS

**Documentation:**
- This file: `~/.openclaw/workspace/RESTAURANT_BOOKING_PROCESS.md`

**Scripts:**
- Template: `/tmp/restaurant_booking_template.py`

**Credentials:**
- Vapi API Key: `~/.openclaw/credentials/services/vapi-credentials.json`
- Phone Numbers: Check via API or dashboard

---

## 📞 PHONE NUMBERS REFERENCE

### Outbound Numbers (For Making Calls)

| ID | Number | Provider | Use Case |
|----|--------|----------|----------|
| de0c5905-... | +1 415 360 0867 | Twilio | International calls (RECOMMENDED) |
| 72241bcf-... | +41 79 467 13 58 | Twilio | Swiss local calls |

**Always use +1 415 number for restaurant bookings** - higher success rate.

---

## 💬 MESSAGE TEMPLATES

### Telegram Success Message
```
🎉 TABLE CONFIRMED!

📍 [RESTAURANT_NAME]
📅 [DATE] at [TIME]
👥 [PARTY_SIZE] people
✅ Status: CONFIRMED

[TRANSCRIPT_SUMMARY]
```

### Email Confirmation
```
Subject: ✅ TABLE CONFIRMED - [RESTAURANT] [DATE] [TIME]

RESERVATION CONFIRMED
==================
Restaurant: [NAME]
Address: [ADDRESS]
Phone: [PHONE]

Booking Details:
==================
Date: [DATE]
Time: [TIME]
Party: [SIZE]
Name: [USER_NAME]
Status: ✅ CONFIRMED

Call Details:
==================
Duration: [DURATION]
Transcript: [FULL_TRANSCRIPT]
Recording: [URL]
```

---

## 🔧 TROUBLESHOOTING

### Issue: Call drops immediately
**Solution:** Use US Twilio number (+1 415 360 0867) instead of Swiss number

### Issue: Restaurant can't understand AI
**Solution:** 
- Slow down speech (speed: 0.9)
- Use clearer phone number pronunciation
- Spell out numbers if needed

### Issue: No answer from restaurant
**Solution:**
- Try calling during business hours
- Verify phone number is correct
- Try alternative numbers if available

### Issue: Call connects but no conversation
**Solution:**
- Check assistant first message is clear
- Verify voice settings (11labs, chris)
- Extend silence timeout

---

## 📊 SUCCESS METRICS

**Target Success Rate:** 80%+

**Average Call Duration:** 60-120 seconds

**Cost Per Call:** ~$0.02-0.05

---

## 📝 EXAMPLE WORKFLOW

### Booking: Amia Neo-Brasserie

**Date:** Feb 27, 2026
**Time:** 7:30 PM
**Party:** 2 people

**Process:**
1. ✅ Gathered details from user
2. ✅ Used +1 415 360 0867 (US Twilio)
3. ✅ Created call payload with slow speech
4. ✅ Executed API call
5. ✅ Waited 4 minutes
6. ✅ Call completed successfully (1m 57s)
7. ✅ Restaurant confirmed table
8. ✅ Sent Telegram confirmation
9. ✅ Sent email confirmation

**Result:** ✅ SUCCESS

---

## 🎓 LESSONS LEARNED

### What Works:
- ✅ US Twilio number for international calls
- ✅ Slower speech speed (0.9)
- ✅ Clear, complete first message
- ✅ Waiting 4-5 minutes for full conversation
- ✅ Always confirming before hanging up

### What Doesn't Work:
- ❌ Swiss number for international calls (connection issues)
- ❌ Speaking too fast
- ❌ Incomplete information
- ❌ Hanging up too quickly
- ❌ Not asking for confirmation

---

## 🔐 SECURITY NOTES

**API Keys:**
- Vapi Key: Stored in credentials
- Never expose in logs or messages
- Rotate periodically

**Phone Numbers:**
- User's phone number: Protect privacy
- Only share with restaurants when booking

**Recording:**
- Calls are recorded for quality
- Store securely
- Delete after confirmation period

---

## 📞 EMERGENCY CONTACTS

**If booking fails:**
- Call restaurant directly
- Use backup phone numbers
- Try alternative booking methods (website, app)

**Technical Issues:**
- Vapi Dashboard: https://dashboard.vapi.ai
- Twilio Console: https://console.twilio.com
- ElevenLabs: https://elevenlabs.io

---

## ✅ PRE-FLIGHT CHECKLIST

Before every booking:

- [ ] Restaurant phone number confirmed
- [ ] Date/time agreed with user  
- [ ] Party size confirmed
- [ ] User's callback number available
- [ ] Using US Twilio number (+1 415...)
- [ ] Vapi API key valid
- [ ] Enough API credits (>$0.10)
- [ ] Telegram access confirmed
- [ ] Email access confirmed

---

## 📝 CHANGE LOG

| Date | Change | By |
|------|--------|-----|
| 2026-02-27 | Created process doc | Milfred |
| 2026-02-27 | Added US Twilio number as standard | Milfred |
| 2026-02-27 | Documented Amia booking success | Milfred |

---

**Next Review:** March 27, 2026

**Owner:** Executive Assistant (Milfred)

**Status:** ACTIVE - Use for all restaurant bookings