# Remote Access Analysis for Alex Corp Dashboard & Mission Control
**Date:** February 23, 2026  
**Request:** Secure remote access with Google SSO for single email address

---

## Executive Summary

You need secure remote access to:
1. **Alex Corp Dashboard** (Streamlit - localhost:8501)
2. **Mission Control Plane** (localhost:3000)

**Requirements:**
- ✅ Remote access from anywhere
- ✅ Google Single Sign-On (SSO)
- ✅ One email address only (brunneralexandre77@gmail.com)
- ✅ Secure (encrypted, authenticated)

---

## OPTION 1: Cloudflare Tunnel + Access (RECOMMENDED) ⭐

### Overview
Expose your local Mac Mini dashboards securely through Cloudflare's network with built-in Google SSO.

### How It Works
```
Your Mac Mini (Zurich)
    ├─ Plane (localhost:3000) ──┐
    ├─ Dashboard (localhost:8501)─┼──► Cloudflare Tunnel ──► Cloudflare Edge ──► Internet
    └─ Cloudflare daemon        │                              │
                                 └──────────────────────────────┘
                                        ↑ Google SSO Required
```

### Implementation Steps

**Phase 1: Cloudflare Tunnel (2-3 hours)**
1. Create Cloudflare account (free)
2. Install cloudflared daemon on Mac Mini
3. Create tunnel for Plane (plane.alexcorp.yourdomain.com)
4. Create tunnel for Dashboard (dashboard.alexcorp.yourdomain.com)
5. Configure DNS records

**Phase 2: Google SSO (1-2 hours)**
1. Set up Cloudflare Access (Zero Trust)
2. Create Access application for each subdomain
3. Configure Google OAuth
4. Add allowed email: brunneralexandre77@gmail.com

**Total Time:** 3-5 hours  
**Cost:** $0 (FREE tier)

### Pros ✅
- **FREE** - No monthly cost
- **Secure** - TLS encryption, no open ports
- **Google SSO** - Native integration
- **Fast** - Cloudflare's global CDN
- **Custom domain** - Professional URLs
- **No VPS needed** - Uses your Mac Mini
- **DDoS protection** - Built-in

### Cons ❌
- **Mac Mini must stay on** - 24/7 uptime required
- **Home internet dependent** - If your internet drops, access drops
- **Initial setup** - Technical configuration needed
- **Cloudflare dependency** - If Cloudflare has issues, you have issues

### Security Risks 🛡️
| Risk | Level | Mitigation |
|------|-------|------------|
| Exposing local network | LOW | Tunnel is outbound-only, no port forwarding |
| Cloudflare breach | LOW | End-to-end encryption, they can't read data |
| Unauthorized access | LOW | Google SSO + specific email whitelist |
| Home internet outage | MEDIUM | Backup 4G/5G connection recommended |
| Mac Mini crash | MEDIUM | Auto-start scripts, health monitoring |

### Monthly Costs
| Item | Cost |
|------|------|
| Cloudflare Tunnel | FREE |
| Cloudflare Access (up to 50 users) | FREE |
| Google OAuth | FREE |
| Domain (optional) | ~$12/year |
| **Total** | **$0-1/month** |

---

## OPTION 2: Deploy to Cloud VPS (AWS/GCP/Azure)

### Overview
Move Plane and Dashboard to a cloud server with 24/7 uptime and professional infrastructure.

### How It Works
```
Cloud VPS (AWS/GCP/Azure)
    ├─ Plane (docker) ───────┐
    ├─ Dashboard (docker) ────┼──► Internet ──► You (with Google SSO)
    ├─ PostgreSQL ────────────┤
    └─ Nginx (reverse proxy) ─┘
```

### Implementation Steps

**Phase 1: VPS Setup (4-6 hours)**
1. Rent VPS ($5-20/month)
2. Install Docker & Docker Compose
3. Deploy Plane (self-hosted)
4. Deploy Dashboard (Streamlit)
5. Configure PostgreSQL
6. Set up Nginx reverse proxy

**Phase 2: Security & SSO (3-4 hours)**
1. Configure SSL certificates (Let's Encrypt)
2. Set up Google OAuth
3. Configure SSO middleware
4. Add email whitelist
5. Security hardening

**Phase 3: Data Migration (2-3 hours)**
1. Export Plane data from Mac Mini
2. Import to cloud PostgreSQL
3. Transfer documents
4. Test everything

**Total Time:** 9-13 hours  
**Cost:** $5-20/month ongoing

### Pros ✅
- **Always on** - 24/7 uptime, no dependency on your Mac Mini
- **Professional** - Custom domain, SSL, reliable
- **Scalable** - Can add more services easily
- **Fast** - Data center internet (not home connection)
- **Backup** - Automated backups available
- **Mobile-friendly** - Works from anywhere, any device

### Cons ❌
- **Monthly cost** - $5-20/month forever
- **Migration effort** - Moving everything to cloud
- **Data transfer** - Uploading all files/settings
- **Maintenance** - OS updates, security patches
- **Learning curve** - If not familiar with cloud/VPS
- **Lock-in** - Dependent on cloud provider

### Security Risks 🛡️
| Risk | Level | Mitigation |
|------|-------|------------|
| VPS compromise | MEDIUM | Regular updates, firewall, fail2ban |
| Data breach | LOW | Encrypted at rest, SSL in transit |
| Unauthorized access | LOW | Google SSO + IP whitelist |
| Provider outage | LOW | Multi-region backup (extra cost) |
| Data loss | LOW | Automated backups ($2-5/month) |

### Monthly Costs
| Item | Cost |
|------|------|
| VPS (2GB RAM, 1 CPU) | $5-10/month |
| Additional storage | $2-5/month |
| Backups | $2-5/month |
| Domain | $12/year |
| **Total** | **$9-20/month** |

---

## OPTION 3: Tailscale (Private Mesh VPN)

### Overview
Create a private mesh network between your devices. Access Mac Mini as if on same local network.

### How It Works
```
Your Phone (Paris) ──► Tailscale Network ──► Mac Mini (Zurich)
Your Laptop (London) ──► (encrypted mesh) ──► Plane + Dashboard
```

### Implementation Steps

**Setup (30 minutes)**
1. Install Tailscale on Mac Mini
2. Install Tailscale on your devices (phone, laptop)
3. Authenticate with Google account
4. Access via Tailscale IP (100.x.x.x)

**Total Time:** 30 minutes  
**Cost:** $0 (FREE for personal use up to 20 devices)

### Pros ✅
- **Extremely simple** - 30 minute setup
- **FREE** - Personal use up to 20 devices
- **Secure** - WireGuard encryption
- **Fast** - Direct peer-to-peer when possible
- **No configuration** - Works out of the box
- **Google auth** - Uses your Google account

### Cons ❌
- **Must install app** - On every device you use
- **No custom domain** - Access via IP or MagicDNS
- **Mac Mini still needed** - Must stay on
- **No web access** - Need Tailscale app (can't use from random computer)
- **No SSO portal** - Just network access, no dashboard

### Security Risks 🛡️
| Risk | Level | Mitigation |
|------|-------|------------|
| Tailscale breach | LOW | Zero-trust architecture |
| Device compromise | MEDIUM | Device-level security |
| Mac Mini crash | MEDIUM | Same as Option 1 |

### Monthly Costs
| Item | Cost |
|------|------|
| Tailscale Personal | FREE |
| **Total** | **$0** |

---

## OPTION 4: Plane Cloud (SaaS) + Vercel Dashboard

### Overview
Use hosted versions: Plane Cloud for project management, Vercel for dashboard.

### How It Works
```
Plane Cloud (SaaS) ──────┐
                         ├──► Internet ──► You (Google SSO)
Vercel (Dashboard) ──────┘
```

### Implementation Steps

**Setup (2-3 hours)**
1. Sign up for Plane Cloud ($10-50/month)
2. Export data from local Plane
3. Import to Plane Cloud
4. Deploy Dashboard to Vercel (free)
5. Configure Google SSO on both

**Total Time:** 2-3 hours  
**Cost:** $10-50/month

### Pros ✅
- **No server management** - Fully hosted
- **Always on** - 99.9% uptime guarantee
- **Easy** - No technical setup
- **Mobile apps** - Native iOS/Android apps
- **Collaboration** - Built for teams

### Cons ❌
- **Expensive** - $10-50/month
- **Less control** - Can't customize much
- **Data residency** - Data on their servers
- **Migration** - Moving all data
- **Vendor lock-in** - Hard to switch later

### Monthly Costs
| Item | Cost |
|------|------|
| Plane Cloud (Pro) | $10-50/month |
| Vercel (Hobby) | FREE |
| **Total** | **$10-50/month** |

---

## COMPARISON MATRIX

| Feature | Option 1: Cloudflare ⭐ | Option 2: VPS | Option 3: Tailscale | Option 4: SaaS |
|---------|----------------------|---------------|---------------------|----------------|
| **Setup Time** | 3-5 hours | 9-13 hours | 30 min | 2-3 hours |
| **Monthly Cost** | $0 | $9-20 | $0 | $10-50 |
| **Google SSO** | ✅ Yes | ✅ Yes | ⚠️ Google Auth | ✅ Yes |
| **Custom Domain** | ✅ Yes | ✅ Yes | ⚠️ MagicDNS | ✅ Yes |
| **24/7 Uptime** | ⚠️ Depends on Mac | ✅ Yes | ⚠️ Depends on Mac | ✅ Yes |
| **Security** | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐⭐ |
| **Ease of Use** | ⭐⭐⭐ | ⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **Flexibility** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ⭐⭐ | ⭐⭐ |
| **Maintenance** | Low | Medium | Low | None |
| **Single Email** | ✅ Yes | ✅ Yes | ✅ Yes | ✅ Yes |

---

## MY RECOMMENDATION

### For Your Situation: **Option 1 (Cloudflare Tunnel + Access)**

**Why:**
1. **FREE** - No monthly cost
2. **Google SSO** - Exactly what you want
3. **Professional** - Custom domain, fast, secure
4. **Single email** - Easy to configure
5. **Your data stays local** - On your Mac Mini
6. **Fast to implement** - 3-5 hours

**Trade-off:** Mac Mini must stay on (but you already have it running 24/7 for Gordon)

---

## IMPLEMENTATION PLAN (Option 1)

### Week 1: Setup
**Day 1 (2 hours):** Cloudflare Tunnel
- [ ] Create Cloudflare account
- [ ] Install cloudflared on Mac Mini
- [ ] Create tunnels for Plane (3000) and Dashboard (8501)
- [ ] Test local access

**Day 2 (2 hours):** Google SSO
- [ ] Set up Cloudflare Access (Zero Trust)
- [ ] Configure Google OAuth
- [ ] Add brunneralexandre77@gmail.com to allowlist
- [ ] Test SSO login

**Day 3 (1 hour):** Domain & Polish
- [ ] Configure custom domain (optional but recommended)
- [ ] Test from phone/laptop
- [ ] Document URLs

### URLs You'll Access
```
https://plane.alexcorp.com  → Mission Control
https://dashboard.alexcorp.com → Alex Corp Dashboard
```

---

## NEXT STEPS

**Please confirm:**

1. **Which option do you prefer?** (I recommend Option 1)
2. **Do you have a domain?** (e.g., alexcorp.com, alexbrunner.ch)
3. **When should we start?** (I can begin today if you approve)
4. **Should I purchase a domain?** (~$12/year for professional look)

**Estimated timeline:** 3-5 hours of work, ready by tomorrow

**Do you want me to proceed with Option 1 (Cloudflare Tunnel + Google SSO)?** 🚀
