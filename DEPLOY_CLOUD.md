# Deploy to Cloud - Real Public URL in 15 Minutes ☁️

No more `localhost`! Get a real web app everyone can access.

---

## 📋 What You'll Get

✅ Frontend: `yourapp.vercel.app` (Vercel)  
✅ Backend: `yourapp-api.railway.app` (Railway)  
✅ Database: Included with Railway  
✅ Always online  
✅ Free tier available  

---

## 🚀 Step 1: Deploy Backend to Railway (5 min)

### 1.1 Create Railway Account
Go to https://railway.app → Click "Start Free"

### 1.2 Create New Project
1. Click "Create New Project"
2. Select "GitHub" (or skip for now)
3. Name it: `mahoraga-backend`

### 1.3 Add Services

**Add PostgreSQL:**
1. Click "Add Service" → Select "PostgreSQL"
2. Railway creates it automatically
3. You'll see the connection string

**Deploy Backend:**
1. Click "Add Service" → GitHub
2. Or upload code via CLI:
```bash
npm install -g @railway/cli
railway login
railway init
railway up
```

### 1.4 Configure Environment
In Railway dashboard:
1. Go to your backend service
2. Click "Variables"
3. Add:
```
DATABASE_URL=postgresql://...  (Railway auto-fills this)
SECRET_KEY=your-very-long-random-secret-key-12345
```

### 1.5 Get Your API URL
- Railway assigns: `yourproject-api.railway.app`
- Check "Deployments" to confirm it's running
- API will be at: `https://yourproject-api.railway.app`

✅ Backend deployed!

---

## 🎨 Step 2: Deploy Frontend to Vercel (5 min)

### 2.1 Create Vercel Account
Go to https://vercel.com → Sign up

### 2.2 Deploy from GitHub
1. Import your GitHub repo
2. Select `frontend` folder as root
3. Add environment variable:
   - Key: `REACT_APP_API_URL`
   - Value: `https://yourproject-api.railway.app`
4. Click "Deploy"

**If no GitHub:**
```bash
npm install -g vercel
cd frontend
vercel
# Follow prompts, add the API URL when asked
```

### 2.3 Wait 2 Minutes
Vercel builds and deploys automatically.

✅ Frontend deployed! You get a URL like: `yourapp.vercel.app`

---

## 🔗 Step 3: Connect Frontend to Backend

In Vercel dashboard:
1. Go to your project settings
2. Environment Variables
3. Add:
   - `REACT_APP_API_URL=https://yourproject-api.railway.app`
4. Redeploy

Or via CLI: Just update the `.env.production` variable and redeploy.

---

## ✅ Test Your Live App

1. Open: `https://yourapp.vercel.app`
2. Create account (same curl commands as before)
3. Login and use!

**Share the link with anyone!** 🎉

---

## 📊 What's Running Where

| Component | Provider | URL | Cost |
|-----------|----------|-----|------|
| Frontend | Vercel | `yourapp.vercel.app` | Free |
| Backend API | Railway | `yourproject-api.railway.app` | Free tier |
| Database | Railway | Included | Free tier |

---

## 🔧 Troubleshooting

### Frontend shows blank page
```
→ Check browser console (F12) for errors
→ Verify REACT_APP_API_URL is set correctly
→ Redeploy Vercel
```

### Can't reach API
```
→ Check Railway backend is running: Deployments tab
→ Check API_URL in Vercel environment
→ Check Railway logs for errors
```

### Database won't connect
```
→ Railway PostgreSQL should auto-connect
→ Check DATABASE_URL in Railway variables
→ Run migrations: railway shell → alembic upgrade head
```

---

## 💰 Free Tier Limits

**Vercel:**
- ∞ deployments
- 100GB bandwidth/month
- Very generous for side projects

**Railway:**
- $5/month free credit
- Usually covers small DB + 1 app
- Pay as you go after

---

## 🔐 Production Security

Before going live, update:

```bash
# In Railway backend environment:
SECRET_KEY=         # Generate a long random string
DB_PASSWORD=        # Strong password
```

Never commit `.env` files with secrets!

---

## 📈 Scale Later

Both platforms auto-scale:
- More traffic? Just works.
- Need more power? One click.

---

## 🎯 You Now Have

✅ Real public web app  
✅ No localhost needed  
✅ Share URL with teams  
✅ Always online  
✅ Professional deployment  

**Enjoy!** 🚀
