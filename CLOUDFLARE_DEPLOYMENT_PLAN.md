# CLOUDFLARE SETUP - COMPLETE DEPLOYMENT PLAN
## nougat.ai + All Subdomains

---

## WHAT WE'RE DEPLOYING

### 1. www.nougat.ai (or just nougat.ai)
**Purpose:** Company landing page
**Source:** ~/nougat-website/index.html
**Status:** ✅ Built, ready to deploy

### 2. trading.nougat.ai
**Purpose:** Freqtrade dashboard
**Source:** Mac Mini localhost:8080
**Status:** ✅ Running, needs Cloudflare Tunnel

### 3. mission.nougat.ai
**Purpose:** Mission Control dashboard
**Source:** Mac Mini localhost:8502
**Status:** ✅ Running, needs Cloudflare Tunnel

---

## STEP 1: CREATE CLOUDFLARE ACCOUNT (YOU DO THIS)

### Instructions:
1. Go to https://dash.cloudflare.com/sign-up
2. Enter your email: brunneralexandre77@gmail.com
3. Create password
4. Verify email (check inbox)
5. **Once done, tell me and I'll continue**

**I cannot do this for you** (requires your email verification)

---

## STEP 2: ADD DOMAIN TO CLOUDFLARE (YOU DO THIS)

### After account created:
1. Click "Add Site" in Cloudflare dashboard
2. Enter: nougat.ai
3. Select plan: **FREE**
4. Cloudflare will scan DNS records
5. **Copy the nameservers Cloudflare gives you**

---

## STEP 3: UPDATE GODADDY NAMESERVERS (YOU DO THIS)

### In GoDaddy:
1. Login to GoDaddy
2. Find nougat.ai domain
3. Go to DNS settings
4. Change nameservers to Cloudflare's:
   - Example: lara.ns.cloudflare.com
   - Example: greg.ns.cloudflare.com
   - (Cloudflare will give you exact ones)
5. **Save and wait 5-30 minutes**

---

## STEP 4: I DEPLOY EVERYTHING

Once you've done Steps 1-3, I will:

### A) Deploy Website (www.nougat.ai)
```bash
# I'll create Cloudflare Pages project
# Upload ~/nougat-website/index.html
# Connect to nougat.ai
```

### B) Create Tunnels (trading.nougat.ai & mission.nougat.ai)
```bash
# Create tunnel for Freqtrade (port 8080)
# Create tunnel for Mission Control (port 8502)
# Configure DNS records
# Set up auto-start
```

### C) Create Unified Dashboard
```bash
# Simple landing page with links to:
# - trading.nougat.ai
# - mission.nougat.ai
# - Company info
```

---

## FOR CLAUDE CODE WEBSITE

### Option A: You Run Claude Code
**You do this:**
```bash
# 1. Open Terminal
# 2. Type: claude
# 3. Give it this prompt:
```

**Prompt for Claude:**
"Create a modern, professional website for 'Nougat AI' - an AI automation company. 

Requirements:
- Tech/AI aesthetic (dark theme with gradient accents)
- Sections: Hero, Features (AI Trading, Content Automation, Intelligent Agents), About, Contact
- Modern animations and smooth scrolling
- Fully responsive
- Deploy to Cloudflare Pages at ~/nougat-website-v2/

Use:
- HTML5 + CSS3 + vanilla JavaScript
- Modern CSS (Grid, Flexbox, custom properties)
- Inter or similar modern font
- Gradient backgrounds (purple/blue like current tech sites)
- Card-based design
- Professional but cutting-edge feel

Make it impressive and modern."

### Option B: I Guide You Step by Step
**I provide:**
1. Exact commands to run
2. File structure
3. Code snippets
4. Deployment steps

**You run the commands in Terminal**

### Option C: I Create Advanced Version
**I build:**
- Multi-page site
- Animations
- Contact forms
- Blog section
- More features

**Deploy:** To Cloudflare Pages

---

## CURRENT STATUS CHECKLIST

### Ready to Deploy:
- ✅ Freqtrade (running, localhost:8080)
- ✅ Mission Control (running, localhost:8502)
- ✅ Basic website (~/nougat-website/index.html)

### Waiting For You:
- ⏳ Cloudflare account creation
- ⏳ Domain transfer to Cloudflare
- ⏳ Decision on Claude Code usage

---

## TIMELINE

**Tonight (if you do Steps 1-3 now):**
- Website live on nougat.ai (30 min)
- Trading dashboard on trading.nougat.ai (30 min)
- Mission Control on mission.nougat.ai (30 min)

**This Week:**
- Enhance website with Claude Code (2-3 hours)
- Add more features
- Polish design

---

## WHAT YOU NEED TO DO RIGHT NOW

1. **Create Cloudflare account:** https://dash.cloudflare.com/sign-up
2. **Add nougat.ai domain**
3. **Copy the nameservers they give you**
4. **Update GoDaddy DNS with those nameservers**
5. **Tell me when done**

**Then I deploy everything.**

---

## QUESTIONS

**Q: How long does nameserver change take?**  
A: 5-30 minutes usually

**Q: Is Cloudflare free?**  
A: Yes, everything we need is on free plan

**Q: Will there be downtime?**  
A: Minimal (5-10 minutes during DNS switch)

**Q: Can I use Claude Code for website?**  
A: Yes, you run it, I guide you or provide prompts

---

**Ready to start?**  
**Go create the Cloudflare account and let me know when you're at Step 4.**