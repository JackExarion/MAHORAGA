# Deploy to Cloud - Real Public URL in 15 Minutes ☁️

No more `localhost`! Get a real web app everyone can access.

**Recommended:** Use **Render** for backend + database (free tier) + **Vercel** for frontend

See [DEPLOY_RENDER.md](DEPLOY_RENDER.md) for the complete, free deployment guide.

---

## 📋 What You'll Get

✅ Frontend: `yourapp.vercel.app` (Vercel)  
✅ Backend: `yourapp-api.onrender.com` (Render)  
✅ Database: PostgreSQL on Render (free tier, 10GB)  
✅ Always online  
✅ Free tier available  

---

## 🚀 Quick Start: Use Render + Vercel

**See [DEPLOY_RENDER.md](DEPLOY_RENDER.md) for complete instructions**

The short version:
1. Create Render account at https://render.com
2. Deploy PostgreSQL database (2 min)
3. Deploy backend service (5 min)
4. Connect frontend environment variable
5. Deploy to Vercel (2 min)

Done! ✅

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
