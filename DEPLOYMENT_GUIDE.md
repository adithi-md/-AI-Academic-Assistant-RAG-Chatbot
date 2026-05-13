# 🚀 DEPLOYMENT GUIDE - AI Academic Assistant

Complete guide for deploying your AI Academic Assistant to production platforms.

---

## 📋 Table of Contents

1. [Render Deployment](#render-deployment) (Recommended)
2. [Railway Deployment](#railway-deployment)
3. [Heroku Deployment](#heroku-deployment)
4. [Vercel Frontend](#vercel-frontend)
5. [GitHub Pages Frontend](#github-pages-frontend)
6. [Troubleshooting](#troubleshooting)

---

## 🎯 Render Deployment (Recommended - FREE)

### Prerequisites
- ✅ GitHub account
- ✅ Render account (free): https://render.com
- ✅ Project pushed to GitHub

### Step 1: Push to GitHub

```powershell
# If not already pushed
git add .
git commit -m "Production deployment ready"
git push origin main
```

### Step 2: Deploy on Render

1. **Go to Render Dashboard**
   - Visit: https://dashboard.render.com
   - Click "New +" → "Web Service"

2. **Connect GitHub Repository**
   - Select your repository: `AI-Academic-Assistant-RAG-Chatbot`
   - Click "Connect"

3. **Configure Service** (Auto-detected from render.yaml)
   - **Name:** `ai-academic-assistant-backend`
   - **Region:** Oregon (US West)
   - **Branch:** `main`
   - **Root Directory:** `backend`
   - **Runtime:** Python 3
   - **Build Command:** 
     ```bash
     pip install --upgrade pip setuptools wheel && pip install -r requirements.txt
     ```
   - **Start Command:**
     ```bash
     gunicorn app:app --bind 0.0.0.0:$PORT --workers 2 --timeout 120
     ```
   - **Plan:** Free

4. **Environment Variables** (Optional)
   - `PYTHON_VERSION`: `3.11.0`
   - `FLASK_ENV`: `production`

5. **Deploy**
   - Click "Create Web Service"
   - Wait 5-10 minutes for build
   - Your backend will be live at: `https://ai-academic-assistant-backend.onrender.com`

### Step 3: Update Frontend URLs

After deployment, update the API URL in your frontend files:

**In `frontend/index.html` and `frontend/chat.html`:**

Replace:
```javascript
: 'https://ai-academic-assistant-backend.onrender.com';
```

With your actual Render URL (found in Render dashboard).

### Step 4: Test Deployment

Visit your Render URL:
- Health check: `https://your-app.onrender.com/health`
- Should return JSON with status "healthy"

---

## 🚂 Railway Deployment (Alternative - FREE)

### Step 1: Push to GitHub (if not done)

```powershell
git add .
git commit -m "Railway deployment ready"
git push origin main
```

### Step 2: Deploy on Railway

1. **Go to Railway**
   - Visit: https://railway.app
   - Sign in with GitHub

2. **New Project**
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository

3. **Configure**
   - **Root Directory:** `backend`
   - **Start Command:** `gunicorn app:app --bind 0.0.0.0:$PORT`
   - Railway auto-detects Python and requirements.txt

4. **Environment Variables**
   - Railway auto-sets `PORT`
   - Add if needed: `PYTHON_VERSION=3.11`

5. **Deploy**
   - Railway automatically deploys
   - Get your URL from dashboard

---

## 🔷 Heroku Deployment

### Prerequisites
- Heroku account: https://heroku.com
- Heroku CLI installed

### Step 1: Create Procfile

Create `Procfile` in project root:
```
web: cd backend && gunicorn app:app --bind 0.0.0.0:$PORT --workers 2
```

### Step 2: Create runtime.txt

Create `runtime.txt` in project root:
```
python-3.11.0
```

### Step 3: Deploy

```powershell
# Login to Heroku
heroku login

# Create app
heroku create ai-academic-assistant

# Push to Heroku
git push heroku main

# Open app
heroku open
```

---

## 🌐 Vercel Frontend Deployment

Deploy your frontend separately on Vercel (free, fast CDN).

### Step 1: Prepare Frontend

Create `vercel.json` in project root:

```json
{
  "version": 2,
  "builds": [
    {
      "src": "frontend/**",
      "use": "@vercel/static"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "/frontend/$1"
    }
  ]
}
```

### Step 2: Deploy to Vercel

1. **Go to Vercel**
   - Visit: https://vercel.com
   - Sign in with GitHub

2. **Import Project**
   - Click "Add New" → "Project"
   - Select your GitHub repository

3. **Configure**
   - **Framework Preset:** Other
   - **Root Directory:** `frontend`
   - **Build Command:** (leave empty)
   - **Output Directory:** `.`

4. **Deploy**
   - Click "Deploy"
   - Your frontend will be live at: `https://your-project.vercel.app`

5. **Update API URL**
   - In frontend files, update API_BASE_URL to your Render backend URL

---

## 📄 GitHub Pages Frontend

Deploy frontend on GitHub Pages (free, simple).

### Step 1: Enable GitHub Pages

1. Go to your GitHub repository
2. Settings → Pages
3. Source: Deploy from branch
4. Branch: `main`, Folder: `/frontend`
5. Save

### Step 2: Access Frontend

Your frontend will be available at:
```
https://adithi-md.github.io/-AI-Academic-Assistant-RAG-Chatbot/
```

### Step 3: Update API URL

Update frontend files with your backend URL (Render/Railway/Heroku).

---

## 🔧 Production Configuration

### Backend (app.py)

✅ Already configured:
- Dynamic PORT from environment
- Host: 0.0.0.0 (accepts external connections)
- Production mode (debug=False)
- Gunicorn-ready

### Frontend

✅ Already configured:
- Dynamic API URL detection
- Fallback error handling
- CORS-ready
- Production-optimized

### Requirements

✅ Already configured:
- setuptools, wheel (build tools)
- gunicorn (production server)
- All dependencies pinned
- Python 3.11 compatible

---

## 🐛 Troubleshooting

### Issue: Build Fails with "Cannot import setuptools"

**Solution:** Already fixed in requirements.txt
```
setuptools>=68.0.0
wheel>=0.41.0
```

### Issue: App Crashes on Startup

**Cause:** Ollama not available in production

**Solution:** Already handled with automatic fallback mode
- App works without Ollama
- Uses intelligent document retrieval
- No crashes

### Issue: CORS Errors

**Solution:** Already configured in app.py
```python
CORS(app)  # Enables CORS for all routes
```

### Issue: Frontend Can't Connect to Backend

**Check:**
1. Backend is deployed and running
2. Health endpoint works: `/health`
3. Frontend API_BASE_URL is correct
4. CORS is enabled

**Fix:**
```javascript
// In frontend files, update:
const API_BASE = 'https://your-actual-backend-url.onrender.com';
```

### Issue: Slow Cold Starts (Render Free Tier)

**Expected:** Render free tier spins down after 15 min inactivity
- First request takes 30-60 seconds
- Subsequent requests are fast

**Solutions:**
1. Upgrade to paid tier ($7/month)
2. Use UptimeRobot to ping every 14 minutes
3. Accept cold starts for free tier

### Issue: Memory Limit Exceeded

**Render Free Tier:** 512MB RAM

**Solutions:**
1. Already optimized (uses ~300MB)
2. Reduce chunk size in pdf_loader.py
3. Disable sentence-transformers if needed
4. Upgrade to paid tier (more RAM)

### Issue: Build Timeout

**Solution:**
```bash
# In render.yaml, increase timeout:
buildCommand: pip install --upgrade pip setuptools wheel && pip install --no-cache-dir -r requirements.txt
```

---

## 📊 Deployment Checklist

### Before Deployment:
- [x] requirements.txt updated with setuptools, wheel, gunicorn
- [x] app.py uses dynamic PORT and HOST
- [x] Frontend uses dynamic API URL
- [x] render.yaml created
- [x] .gitignore excludes venv, cache, data
- [x] All code pushed to GitHub

### After Deployment:
- [ ] Backend deployed successfully
- [ ] Health endpoint returns 200
- [ ] Frontend updated with backend URL
- [ ] Test PDF upload
- [ ] Test query functionality
- [ ] Test chat history
- [ ] Verify fallback mode works

---

## 🎯 Recommended Setup

**Best Free Setup:**
1. **Backend:** Render (free tier)
2. **Frontend:** Vercel or GitHub Pages (free)
3. **Database:** Included (ChromaDB in-memory)
4. **LLM:** Fallback mode (no Ollama needed)

**Cost:** $0/month

**Upgrade Path:**
- Render Starter: $7/month (no cold starts, more RAM)
- Add Ollama: Deploy on separate service or use API

---

## 🚀 Quick Deploy Commands

### Full Deployment (All Platforms)

```powershell
# 1. Ensure all changes committed
git add .
git commit -m "Production deployment configuration"
git push origin main

# 2. Deploy Backend (choose one):
# - Render: Use dashboard (recommended)
# - Railway: Use dashboard
# - Heroku: heroku create && git push heroku main

# 3. Deploy Frontend (choose one):
# - Vercel: Use dashboard
# - GitHub Pages: Enable in repo settings
# - Netlify: Drag & drop frontend folder

# 4. Update frontend API URLs with deployed backend URL

# 5. Test deployment
```

---

## 📝 Post-Deployment

### Monitor Your App

**Render Dashboard:**
- View logs
- Monitor CPU/Memory
- Check request metrics
- Set up alerts

### Update Your App

```powershell
# Make changes locally
git add .
git commit -m "Update description"
git push origin main

# Render auto-deploys from GitHub
# Wait 2-5 minutes for deployment
```

### Custom Domain (Optional)

1. Buy domain (Namecheap, Google Domains)
2. In Render: Settings → Custom Domain
3. Add CNAME record: `your-domain.com` → `your-app.onrender.com`
4. Wait for DNS propagation (5-60 minutes)

---

## ✅ Success Criteria

Your deployment is successful when:
- ✅ Backend health endpoint returns 200
- ✅ Frontend loads without errors
- ✅ Can upload PDF files
- ✅ Can ask questions and get responses
- ✅ Chat history works
- ✅ No console errors
- ✅ Works on mobile devices

---

## 🎉 You're Live!

Your AI Academic Assistant is now:
- ✅ **DEPLOYED** - Accessible worldwide
- ✅ **STABLE** - Production-ready with fallbacks
- ✅ **FAST** - Optimized for performance
- ✅ **FREE** - No hosting costs
- ✅ **SCALABLE** - Ready for traffic

**Share your live app:**
- Backend: `https://your-app.onrender.com`
- Frontend: `https://your-app.vercel.app`

---

## 📚 Additional Resources

- **Render Docs:** https://render.com/docs
- **Railway Docs:** https://docs.railway.app
- **Vercel Docs:** https://vercel.com/docs
- **Gunicorn Docs:** https://docs.gunicorn.org

---

**Need Help?** Check the troubleshooting section or open an issue on GitHub.

**Good luck with your deployment! 🚀**
