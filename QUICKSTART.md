# Quick Start - Get Running in 2 Minutes

## Option A: Cloud (Recommended) ☁️
Want a real web app? Deploy to Vercel + Render:
→ See **[DEPLOY_CLOUD.md](DEPLOY_CLOUD.md)** (15 minutes, then everyone can access it!)

---

## Option B: Local (Docker) 🖥️

## 1️⃣ Start Everything
```bash
cd MAHORAGA
docker-compose up -d
```

Done! Services are running. ✅

## 2️⃣ Open Dashboard
Go to **http://localhost:3000**

> **Problem?** Make sure Docker Desktop is running (check your taskbar/system tray)

## 3️⃣ Create Account (One-time)
Open a terminal and run:
```bash
# Create tenant (copy the "id" from response)
curl -X POST http://localhost:8003/register-tenant \
  -H "Content-Type: application/json" \
  -d '{"name": "mycompany"}'

# Create user (paste the tenant id below)
curl -X POST http://localhost:8003/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "admin",
    "email": "admin@test.com",
    "password": "test123",
    "tenant_id": "PASTE_TENANT_ID_HERE"
  }'
```

## 4️⃣ Login
- Username: `admin`
- Password: `test123`

## That's It! 🎉

---

## Issues?

**Docker won't start?**
```bash
docker-compose down
docker-compose up -d
```

**Still stuck?** Use cloud deployment instead (see top) ☁️

---

## Quick Links

| What | Local | Cloud |
|------|-------|-------|
| Dashboard | http://localhost:3000 | yourapp.vercel.app |
| API | http://localhost:8000 | yourapi.onrender.com |
| Docs | http://localhost:8000/docs | yourapi.onrender.com/docs |

**Last Updated**: March 2026
