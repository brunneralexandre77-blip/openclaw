# Alex Corp - Folder Structure Guide

**Created:** February 15, 2026  
**Purpose:** Organize all AI, business, and project files

---

## 📁 FOLDER STRUCTURE

```
AlexCorp/
├── AI_Content/                    # All AI-generated content
│   ├── Images/
│   │   ├── 01_Base_Persona/       # Original AI character references
│   │   ├── 02_Beach_Summer/       # Beach/swimwear photos
│   │   ├── 03_Gym_Fitness/        # Workout/fitness photos
│   │   ├── 04_Casual_Lifestyle/   # Coffee shop, daily life
│   │   ├── 05_Professional/       # Business attire, office
│   │   ├── 06_Night_Out/          # Evening, events, dresses
│   │   └── 07_Selected_For_Posting/  # Final images for social media
│   ├── Prompts/                   # All AI prompts used
│   └── Videos/                    # HeyGen/AI videos
│
├── Business/                      # Business operations
│   ├── Trading/                   # Trading bot data, reports
│   ├── Contracts/                 # Service agreements, NDAs
│   └── Invoices/                  # Billing, receipts
│
├── Agents/                        # AI agent configurations
│   ├── Configs/                   # Agent settings, prompts
│   ├── Scripts/                   # Automation scripts
│   └── Logs/                      # Execution logs
│
├── Memory/                        # Continuity & records
│   ├── Daily_Logs/                # What happened each day
│   ├── Long_Term/                 # Important decisions, facts
│   └── Action_Items/              # Pending tasks
│
├── Credentials/                   # API keys (secured)
└── Projects/                      # Major initiatives
    ├── Active/                    # Current projects
    ├── Completed/                 # Finished projects
    └── Archive/                   # Old/inactive
```

---

## 🎨 AI_CONTENT FOLDER

### Images Organization:

**01_Base_Persona/**
- Original character reference images
- Base face/body for consistency
- Lara Croft style references

**02_Beach_Summer/**
- Swimsuit photos
- Beach backgrounds
- Summer vibes

**03_Gym_Fitness/**
- Workout clothes
- Gym settings
- Athletic poses

**04_Casual_Lifestyle/**
- Coffee shop scenes
- Daily life moments
- Casual outfits

**05_Professional/**
- Business attire
- Office settings
- Headshots

**06_Night_Out/**
- Evening dresses
- Event/nightlife
- Glamorous looks

**07_Selected_For_Posting/**
- Final curated images
- Ready for social media
- Approved content

---

## 📋 CURRENT STATUS

### AI Models Available:
| Model | Location | Status |
|-------|----------|--------|
| **Qwen 2.5 14B** | Ollama (port 11434) | ✅ Ready (9GB) |
| **Llama 3.1 8B** | Ollama (port 11434) | ✅ Ready (4.9GB) |
| **Kimi K2.5** | Cloud API | ✅ Default |

### Active Projects:
- [x] AI Persona Creation (Leonardo.ai)
- [x] Trading Bot (Binance)
- [x] Phone System (Vapi + ElevenLabs)
- [ ] Video Content (HeyGen - pending)
- [ ] OnlyFans Launch (planning)

---

## 🔐 SECURITY NOTES

**Credentials folder:** Contains API keys, tokens, passwords
- **DO NOT** share this folder
- **DO NOT** commit to git
- **BACK UP** regularly

**Sensitive files:**
- All files in `/Credentials/`
- Trading account details
- Personal information

---

## 🚀 QUICK ACCESS

**Most Used:**
- `AI_Content/Images/07_Selected_For_Posting/` - Ready to post
- `Memory/Daily_Logs/` - What happened today
- `Agents/Scripts/` - Automation tools

**For Milfred (AI Assistant):**
- `Agents/Configs/` - My settings and prompts
- `Memory/Long_Term/` - Facts about you
- `Projects/Active/` - Current work

---

## 📞 SUPPORT

If you can't find something:
1. Check the relevant category folder
2. Search by date (YYYY-MM-DD format)
3. Ask me - I can locate any file

---

**Last Updated:** February 15, 2026  
**Maintained by:** Milfred (AI Assistant)
