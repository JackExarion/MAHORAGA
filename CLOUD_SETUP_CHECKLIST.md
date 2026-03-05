# 🚀 Cloud Deployment Checklist

## Pre-Deployment

- [ ] Create [Railway account](https://railway.app) (free)
- [ ] Create [Vercel account](https://vercel.com) (free)
- [ ] Generate strong `SECRET_KEY` (use [this](https://www.randomkeygen.com/))
- [ ] Update `backend/Dockerfile` with latest dependencies

---

## Deploy Backend (Railway)

### Quick Path (Easiest - 5 minutes)

1. **Go to Railway.app**
2. Click "Create New Project"
3. Choose "Deploy from GitHub" or "Start from Template"
4. Select Python/FastAPI template
5. Upload your `backend/` folder
6. Railway auto-detects and deploys
7. Add PostgreSQL service
8. Set env variables:
   - `DATABASE_URL` → auto-filled from PostgreSQL
   - `SECRET_KEY` → your-generated-long-key

**Done!** You get: `yourapp-api.railway.app`

### Alternative Path (Via CLI)

```bash
npm install -g @railway/cli
railway login
cd backend
railway init
railway add      # Select PostgreSQL
railway up       # Upload and deploy
```

---

## Deploy Frontend (Vercel)

### Quick Path (Easiest - 3 minutes)

1. **Go to Vercel.com**
2. Click "Create New Project"
3. Select your GitHub repo or upload zip
4. Choose `frontend/` as root directory
5. Add environment variable:
   - Key: `REACT_APP_API_URL`
   - Value: `https://yourapp-api.railway.app`
6. Click "Deploy"

**Done!** You get: `yourapp.vercel.app`

### Alternative Path (Via CLI)

```bash
npm install -g vercel
cd frontend
vercel --prod
# When asked, add REACT_APP_API_URL
```

---

## After Deployment

### Test Your Live App
```bash
# Create tenant
curl -X POST https://yourapp-api.railway.app/register-tenant \
  -H "Content-Type: application/json" \
  -d '{"name": "test"}'

# Then visit: https://yourapp.vercel.app
```

### Check Everything Works
- [ ] Frontend loads: `yourapp.vercel.app`
- [ ] Can login
- [ ] Dashboard shows stats
- [ ] Can create experiments
- [ ] API docs work: `yourapp-api.railway.app/docs`

---

## Common Issues & Fixes

### "API not found" error
**Fix:** Check `REACT_APP_API_URL` env var in Vercel is correct

### "Database connection error"
**Fix:** Railway PostgreSQL might be initializing. Wait 2 minutes and retry.

### Page is blank
**Fix:** Check browser console (F12) for errors. Might be CORS issues.

**For more help:** See `DEPLOY_CLOUD.md`

---

## Environment Variables Needed

### Railway Backend
```
DATABASE_URL=postgresql://user:pass@railway.app:5432/db
SECRET_KEY=your-very-long-random-secret-key-min-32-chars
FRONTEND_URL=https://yourapp.vercel.app
```

### Vercel Frontend
```
REACT_APP_API_URL=https://yourapp-api.railway.app
```

---

## Costs

- **Vercel**: Free ($0/month)
- **Railway**: Free tier includes $5 credit (covers small backend + DB)
- **Upgrade anytime**: Pay as you go if you exceed free tier

---

## Next Steps

1. ✅ Deploy backend to Railway
2. ✅ Deploy frontend to Vercel
3. ✅ Test the live app
4. ✅ Share URL with team!

---

**Your live app will be:** `https://yourapp.vercel.app` 🎉
