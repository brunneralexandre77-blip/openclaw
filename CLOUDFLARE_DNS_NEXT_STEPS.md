# CLOUDFLARE DNS SETUP - NEXT STEPS
## For nougat.ai Domain

---

## ✅ CURRENT STATUS

Cloudflare has scanned your domain and found these records:

**Current Records:**
- 2x A records → GoDaddy IPs (parking/default)
- 1x CNAME www → nougat.ai
- 1x CNAME _domainconnect → GoDaddy service
- 1x TXT _dmarc → Email authentication

---

## 🎯 WHAT WE NEED TO DO

### Step 1: Keep Current Records (For Now)

**Leave these as-is:**
- ✅ A records (nougat.ai) - Keep proxied (orange cloud)
- ✅ CNAME www - Keep proxied
- ✅ TXT _dmarc - Keep as DNS only

**Why:** Your domain currently works. We'll update these later when we deploy the website.

---

### Step 2: Add New Records for Subdomains

We need to create:
- `trading.nougat.ai` → Freqtrade dashboard
- `mission.nougat.ai` → Mission Control dashboard

**In Cloudflare DNS page:**

1. Click **"Add Record"**

2. **For trading.nougat.ai:**
   - Type: **CNAME**
   - Name: **trading**
   - Target: (Leave blank for now - we'll get this from Cloudflare Tunnel)
   - TTL: Auto
   - Proxy status: **DNS only** (gray cloud initially)

3. **For mission.nougat.ai:**
   - Type: **CNAME**  
   - Name: **mission**
   - Target: (Leave blank for now)
   - TTL: Auto
   - Proxy status: **DNS only** (gray cloud initially)

---

## 📋 ACTION ITEMS

### What You Do Now:

1. **Continue with Cloudflare setup**
   - Click "Continue" or "Next"
   - Choose **FREE plan**
   - Cloudflare will give you **2 nameservers**

2. **Copy the nameservers** (they look like: lara.ns.cloudflare.com)

3. **Go to GoDaddy** and update nameservers
   - Login → My Products → DNS → Manage
   - Replace GoDaddy nameservers with Cloudflare's
   - Save

4. **Wait 5-30 minutes** for DNS to propagate

### What I Do After:

Once nameservers are updated, I will:

1. **Set up Cloudflare Tunnel** for:
   - trading.nougat.ai → Your Mac Mini (port 8080)
   - mission.nougat.ai → Your Mac Mini (port 8502)

2. **Deploy website** to:
   - www.nougat.ai (and nougat.ai)

---

## 🚀 BOTTOM LINE

**Right now in Cloudflare:**
- ✅ Keep the existing records shown
- ✅ Click "Continue" to get nameservers
- ⏳ Add trading/mission records later (or I can do it via API)

**Don't worry about editing records yet** - we can adjust them after the nameserver switch.

---

## ❓ WHAT TO DO RIGHT NOW

1. **Click "Continue" or "Next" in Cloudflare**
2. **Select FREE plan**
3. **Copy the 2 nameservers they give you**
4. **Tell me what the nameservers are** (so I know it's working)
5. **Then update GoDaddy**

**Ready? What nameservers did Cloudflare give you?**