# Alex Corp - Communication Systems Configuration
**Last Updated:** 2026-02-14  
**Status:** ✅ ACTIVE

---

## 📞 TELEPHONY SYSTEMS

### 1. Twilio (Basic Calls)
**Status:** ✅ Configured  
**Credentials File:** `/Users/milfred/.openclaw/credentials/services/twilio-credentials.json`

```json
{
  "accountSid": "AC5a39d58c0414737e38b455e684e31f9e",
  "phoneNumber": "+18166296225",
  "note": "Twilio test account for phone calling capability"
}
```

**Use Case:**
- Outbound calls with recording
- SMS notifications
- Basic IVR

**Python Usage:**
```python
from twilio.rest import Client
client = Client(account_sid, auth_token)
call = client.calls.create(
    twiml='<Response><Say>Hello</Say></Response>',
    to="+41794671358",
    from_="+18166296225"
)
```

---

### 2. Vapi.ai (Conversational AI)
**Status:** ✅ Configured & Tested  
**Credentials File:** `/Users/milfred/.openclaw/credentials/services/vapi-credentials.json`

```json
{
  "apiKey": "48eb3502-e4b3-4a57-9817-3de31541adab",
  "assistantId": "f5bd0b89-81c9-47b2-b10a-8b2c6e585c07",
  "phoneNumberId": "72241bcf-8f91-4173-9113-6e2ac91270b3",
  "germanAssistantId": "fd8f9227-d6fa-4e21-a39e-aaba03154fe6"
}
```

**Features:**
- ✅ Two-way conversational AI
- ✅ ElevenLabs voice integration
- ✅ Automatic transcription
- ✅ Real-time responses

**Voice:** Chris (ElevenLabs) - Charming, Down-to-Earth

**Python Usage:**
```python
import requests

headers = {
    "Authorization": "Bearer 48eb3502-e4b3-4a57-9817-3de31541adab",
    "Content-Type": "application/json"
}

call_payload = {
    "assistantId": "f5bd0b89-81c9-47b2-b10a-8b2c6e585c07",
    "phoneNumberId": "72241bcf-8f91-4173-9113-6e2ac91270b3",
    "customer": {
        "number": "+41794671358",
        "name": "Alex"
    },
    "assistantOverrides": {
        "voice": {
            "provider": "11labs",
            "voiceId": "iP95p4xoKVk53GoZ742B"
        }
    }
}

response = requests.post(
    "https://api.vapi.ai/call",
    headers=headers,
    json=call_payload
)
```

---

### 3. ElevenLabs (Text-to-Speech)
**Status:** ✅ Configured  
**Credentials File:** `/Users/milfred/.openclaw/credentials/services/elevenlabs-credentials.json`

```json
{
  "apiKey": "sk_a6476e98f92d1414a00e646837f8b4e84b86b62892225e00",
  "defaultVoice": "Chris",
  "defaultVoiceId": "iP95p4xoKVk53GoZ742B",
  "defaultSettings": {
    "stability": 0.4,
    "similarity_boost": 0.8,
    "style": 0.5,
    "use_speaker_boost": true
  }
}
```

**Voice:** Chris (ID: iP95p4xoKVk53GoZ742B)  
**Description:** Charming, Down-to-Earth, Conversational

**Python Usage:**
```python
from elevenlabs import ElevenLabs

client = ElevenLabs(api_key="sk_a6476e98f92d1414a00e646837f8b4e84b86b62892225e00")

audio = client.text_to_speech.convert(
    text="Hello Alex, this is Milfred.",
    voice_id="iP95p4xoKVk53GoZ742B",
    model_id="eleven_multilingual_v2",
    voice_settings={
        "stability": 0.4,
        "similarity_boost": 0.8,
        "style": 0.5,
        "use_speaker_boost": True
    }
)
```

---

## 🎯 USAGE GUIDE

### Making a Conversational Call
1. Use Vapi.ai for two-way conversations
2. Voice: Chris (ElevenLabs)
3. Transcript automatically saved to memory
4. Execute instructions from transcript

### Making a Simple Call
1. Use Twilio for one-way announcements
2. Use ElevenLabs to generate audio file
3. Play audio via Twilio

---

## 📊 TEST RESULTS

**Last Test:** 2026-02-14 14:52 CET  
**Call ID:** 019c5ca2-22a3-744f-8f37-cc166ebf6f41  
**Status:** ✅ SUCCESS  
**Duration:** 63 seconds  
**Transcript:** Saved to memory #17

**What Worked:**
- ✅ Two-way conversation
- ✅ ElevenLabs Chris voice
- ✅ Automatic transcription
- ✅ Memory saving

---

## 🔧 TROUBLESHOOTING

### If calls fail:
1. Check API keys are valid
2. Verify phone number format (+41...)
3. Check Vapi.ai dashboard for errors
4. Review `/tmp/vapi_call.json` for details

### If memory doesn't save:
1. Check SQLite DB: `~/.openclaw/memory/alex_memory.db`
2. Verify Ollama is running: `curl http://localhost:11434/api/tags`
3. Check embeddings are generated

---

## 💾 MEMORY REFERENCES

**Related Memories:**
- #10: Twilio configuration
- #14: Vapi.ai configuration  
- #15-19: Phone call transcripts and summaries

**Files:**
- `/Users/milfred/.openclaw/workspace/COMMUNICATION_SYSTEMS.md` (this file)
- `/Users/milfred/.openclaw/credentials/services/twilio-credentials.json`
- `/Users/milfred/.openclaw/credentials/services/vapi-credentials.json`
- `/Users/milfred/.openclaw/credentials/services/elevenlabs-credentials.json`
