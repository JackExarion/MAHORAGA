# Deploy to Railway - Free Public URL in 15 Minutes ☁️

No more `localhost`! Get a real web app everyone can access with Railway (free tier).

---

## 📋 What You'll Get

✅ Backend: `yourapp-api.railway.app` (Railway)  
✅ Database: PostgreSQL included  
✅ Always online  
✅ Free tier available (no credit card needed)  
✅ For frontend: Use Vercel (also free)  

---

## 🚀 Step 1: Install Railway CLI

```bash
npm install -g @railway/cli
railway login
```

---

## 🎨 Step 2: Deploy Backend to Railway (5 min)

### 2.1 Create Railway Project
```bash
railway init
```
- Choose "Empty Project"
- Name: `mahoraga-ml`

### 2.2 Add PostgreSQL Database
```bash
railway add postgresql
```
Railway creates the database automatically.

### 2.3 Deploy Backend
```bash
railway up
```
This deploys your backend code from the current directory.

### 2.4 Set Environment Variables
```bash
railway variables set DATABASE_URL=postgresql://...  # Railway provides this
railway variables set SECRET_KEY=your-very-long-random-secret-key-12345
```

✅ Backend deployed! You get a URL like: `mahoraga-ml.railway.app`

---

## 🚀 Step 3: Deploy Frontend to Vercel (5 min)

### 3.1 Install Vercel CLI
```bash
npm install -g vercel
vercel login
```

### 3.2 Deploy Frontend
```bash
cd frontend
vercel --prod
```
- Link to existing project or create new
- Set build settings if needed

### 3.3 Set API URL
In Vercel dashboard:
- Go to your project settings
- Environment Variables:
  - `REACT_APP_API_URL=https://mahoraga-ml.railway.app`

Redeploy frontend.

✅ Frontend deployed! You get a URL like: `mahoraga-ml.vercel.app`

---

## 🔗 Step 4: Connect Everything

Your frontend now calls the Railway backend automatically.

---

## ✅ Test Your Live App

1. Open: `https://mahoraga-ml.vercel.app`
2. Create account (same curl commands as before)
3. Login and use!

**Share the link with anyone!** 🎉

---

## 📊 What's Running Where

| Component | Provider | URL | Cost |
|-----------|----------|-----|------|
| Frontend | Vercel | `mahoraga-ml.vercel.app` | Free |
| Backend API | Railway | `mahoraga-ml.railway.app` | Free tier (512MB RAM, 1GB disk) |
| Database | Railway | Included | Free tier |

---

## 🔧 Troubleshooting

### Backend won't deploy
```
→ Check railway up output for errors
→ Verify DATABASE_URL is set
→ Check Railway dashboard for logs
```

### Frontend shows API errors
```
→ Verify REACT_APP_API_URL in Vercel
→ Check backend is running on Railway
```

### Database connection fails
```
→ Railway auto-configures DATABASE_URL
→ Check Railway variables tab
```

---

## 💰 Free Tier Limits

**Railway:**
- 512MB RAM
- 1GB disk
- 100 hours/month compute
- PostgreSQL included

**Vercel:**
- 100GB bandwidth/month
- Custom domain free
- Unlimited static sites

---

## 🔐 Production Security

Before going live, update:

```bash
railway variables set SECRET_KEY=generate-a-long-random-string
```

Never commit secrets to code!

---

## 📈 Scale Later

Need more power?
- Railway: Upgrade to paid plans
- Vercel: Auto-scales

---

## 🎯 You Now Have

✅ Real public web app  
✅ No localhost needed  
✅ Share URL with teams  
✅ Always online  
✅ Professional deployment  

**Enjoy!** 🚀