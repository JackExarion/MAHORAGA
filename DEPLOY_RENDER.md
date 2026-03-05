# Deploy to Render - Free & Easy ☁️

**Render.com** is the best free alternative: includes backend, database, and 50+ free hours/month.

---

## 📋 What You'll Get (Free Tier)

✅ Frontend: Vercel (or Render static)  
✅ Backend: Render Web Service (free tier)  
✅ Database: Render PostgreSQL (free tier)  
✅ 10GB storage  
✅ 50 hours compute/month  

---

## 🚀 Step 1: Deploy Frontend to Vercel (2 min)

### 1.1 Connect to Vercel
```bash
npm install -g vercel
cd frontend
npm install
npm run build
vercel
```

Follow the prompts. You'll get a URL like: `mahoraga.vercel.app`

**Save this URL** - you'll need it for the backend.

---

## 🚀 Step 2: Deploy to Render (10 min)

### 2.1 Sign Up on Render
Go to [https://render.com](https://render.com) and sign up with GitHub

### 2.2 Create PostgreSQL Database

1. Click **New +** → **PostgreSQL**
2. Name: `mahoraga-db`
3. Database: `mahoraga`
4. User: `postgres`
5. Leave password blank (Render generates it)
6. Region: `Oregon` (free tier)
7. Click **Create Database**

⏳ Wait 2-3 minutes. Then copy the **External Database URL** (starts with `postgresql://`)

### 2.3 Deploy Backend

1. Push your code to GitHub (already done ✅)
2. In Render, click **New +** → **Web Service**
3. Connect your GitHub repo
4. Choose the `MAHORAGA` repository
5. Configure:
   - **Name:** `mahoraga-api`
   - **Runtime:** `Python 3.11`
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `uvicorn backend.main:app --host 0.0.0.0 --port 8000`
   - **Plan:** Free

6. Click **Advanced** and add environment variables:
   ```
   DATABASE_URL=<paste from PostgreSQL External URL>
   SECRET_KEY=your-super-secret-key-change-this-12345
   FRONTEND_URL=https://your-vercel-app.vercel.app
   ```

7. Click **Create Web Service**

⏳ Wait 5-10 minutes for deployment. You'll get a URL like: `mahoraga-api.onrender.com`

---

## 🔗 Step 3: Connect Frontend to Backend

1. In Vercel dashboard, go to your project settings
2. Add environment variable:
   ```
   REACT_APP_API_URL=https://mahoraga-api.onrender.com
   ```
3. Redeploy:
   ```bash
   vercel --prod
   ```

---

## ✅ Test Your Live App

1. Open: `https://your-app.vercel.app`
2. Create account and test!
3. Share with anyone! 🎉

---

## 📊 What's Running Where

| Component | Provider | URL | Cost |
|-----------|----------|-----|------|
| Frontend | Vercel | `mahoraga.vercel.app` | Free (unlimited) |
| Backend API | Render | `mahoraga-api.onrender.com` | Free (50 hrs/mo) |
| Database | Render PostgreSQL | Included | Free (10GB) |

---

## 🔧 Troubleshooting

### Service won't deploy
```
→ Check Render build logs (Render dashboard)
→ Ensure DATABASE_URL is correct
→ Check requirements.txt has all needed packages
```

### Frontend shows blank page
```
→ Check Vercel deployment logs
→ Verify REACT_APP_API_URL env var
→ Check browser console (F12) for errors
```

### Can't connect to database
```
→ Check PostgreSQL External URL is copied correctly
→ Wait 5 minutes - DB might still be initializing
→ Click "Connect" in Render to test connection
```

### Service spins down after 15 min of inactivity (free tier)
```
→ Normal on free tier - takes 30 sec to wake up
→ Upgrade to paid ($7/mo) for always-on
```

---

## 💰 Free Tier Limits

**Vercel:**
- Unlimited deployments
- Unlimited bandwidth
- Custom domains

**Render PostgreSQL:**
- 10GB storage
- Free tier database
- Auto-backups

**Render Web Service:**
- 50 compute hours/month (enough for ~100 active users)
- Spins down after 15 min inactivity
- Upgrade to $7/mo for always-on

---

## 🔐 Production Security

Before going live:
```bash
# Generate a strong SECRET_KEY
python -c "import secrets; print(secrets.token_urlsafe(32))"

# Paste in Render environment variables
SECRET_KEY=<generated value>
DATABASE_URL=<PostgreSQL URL>
```

---

## 📈 Scale Later

```
Free tier hits limits? Just upgrade:
- Render Web Service: $7/mo (always-on, more compute)
- PostgreSQL: $15/mo (more storage, backups)
```

---

## 🎯 You Now Have

✅ Real public web app  
✅ No localhost  
✅ Share URL with teams  
✅ Working database  
✅ Professional deployment  

**Go live now!** 🚀
