# Phone Call Etiquette Configuration
# Based on Alex's instructions - Feb 14, 2026

## Key Requirements:

### 1. Wait Time Before Speaking
- **Delay:** 1.5 seconds after connection
- **Purpose:** Allow other person to speak first
- **Implementation:** Add silence/pause in first message

### 2. Turn-Taking (Don't Interrupt)
- **Listen:** Wait for complete silence
- **Confirmation:** Ensure person finished speaking
- **Patience:** Allow natural pauses in conversation

### 3. Audio Quality
- **Background Noise:** Minimize/eliminate
- **Voice Clarity:** High quality
- **Volume:** Consistent, not too loud

---

## Vapi.ai Configuration Updates

### Assistant Prompt Addition:
```
IMPORTANT CONVERSATION RULES:
1. After the call connects, wait 1.5 seconds before speaking to allow the other person to greet you first
2. Never interrupt when someone is speaking - wait for complete silence
3. Allow natural pauses (2-3 seconds) before responding to ensure they've finished
4. Speak clearly and professionally
5. If there's background noise, ask them to repeat rather than guessing
```

### Voice Settings (ElevenLabs):
- **Stability:** 0.4 (slightly more stable)
- **Similarity Boost:** 0.8
- **Style:** 0.3 (slightly less expressive for clarity)
- **Speaker Boost:** Enabled

### Audio Processing:
- Background noise suppression: Enabled
- Echo cancellation: Enabled
- Auto-gain control: Enabled

---

## Implementation Status:
- [x] Instructions saved to memory (#35, #36)
- [ ] Update Vapi.ai assistant prompt
- [ ] Test with next call
- [ ] Verify etiquette improvements

---

## First Message Template (with 1.5s delay):
Instead of immediate greeting, use:
"[1.5 second pause] Hello, thank you for answering..."

Or configure Vapi to delay first message.

---

**Created:** Feb 14, 2026
**By:** Alex's instructions
**Priority:** HIGH


---

## Voice Settings - Human-Like

**Updated:** Feb 14, 2026 (Alex's request)

### ElevenLabs Settings
| Parameter | Value | Effect |
|-----------|-------|--------|
| Stability | 0.35 | More variation, less robotic |
| Style | 0.55 | More expressive, emotional |
| Similarity | 0.75 | Natural voice match |
| Speaker Boost | ON | Enhanced clarity |

### Result
- ✅ More conversational tone
- ✅ Natural inflections  
- ✅ Warmer and friendlier
- ✅ Less monotone
- ✅ Sounds like a real person

### Comparison
**Before:** More stable, consistent, slightly robotic  
**After:** More varied, expressive, human-like

---


## Timing - CORRECTED

**Issue:** 10 seconds was too long for initial greeting
**Fix:** Changed to 1.5 seconds for initial wait

### Current Timing:
| Phase | Duration | Purpose |
|-------|----------|---------|
| **Initial Wait** | **1.5 seconds** | Let them greet first |
| **Conversation** | 10 seconds | Wait for them to finish speaking |

### Why Different?
- **1.5s initial:** Enough for "Hello?" but not awkward silence
- **10s during chat:** Ensures they completely finish their thought

Updated: Feb 14, 2026 (Alex's correction)

