# 🚀 Deploy Your Chatbot Server - Simple Guide

## Why Deploy?
Your chatbot is currently running on your computer (`localhost:8001`), which only works for you. To use it on your Canva website, you need a public URL that anyone can access.

**✅ Updated for Groq**: No Ollama installation needed! Your chatbot now uses Groq Cloud API.

---

## 🎯 Easiest Option: Railway (Recommended)

Railway is the simplest and fastest way to deploy. It's free to start!

### Step 1: Sign Up
1. Go to: https://railway.app
2. Sign up with GitHub (easiest)

### Step 2: Create New Project
1. Click "New Project"
2. Select "Deploy from GitHub repo"
3. Connect your GitHub account
4. Select your repository (or create one first)

### Step 3: Deploy
1. Railway will automatically detect it's a Python app
2. It will use `railway.json` for configuration (already created!)
3. It will install dependencies from `requirements.txt` (includes Groq SDK)
4. It will start with: `uvicorn main:app --host=0.0.0.0 --port=$PORT`
5. Wait 2-3 minutes for deployment
6. **No Ollama needed** - Groq runs in the cloud!

### Step 4: Get Your URL
1. Once deployed, click on your project
2. Click "Settings"
3. Find "Public Domain" or "Generate Domain"
4. Copy the URL (looks like: `your-app.railway.app`)

### Step 5: Update Widget
1. Open `COPY_PASTE_READY.html`
2. Find `YOUR-SERVER-URL.com`
3. Replace with your Railway URL: `https://your-app.railway.app`
4. Save and use in Canva!

---

## 🎯 Alternative: Render (Also Easy)

### Step 1: Sign Up
1. Go to: https://render.com
2. Sign up with GitHub

### Step 2: Create Web Service
1. Click "New +" → "Web Service"
2. Connect your GitHub repository
3. Configure:
   - **Name**: `realestate-chatbot` (or any name)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn main:app --host 0.0.0.0 --port $PORT`
   - **Port**: Leave blank (auto-detected)

### Step 3: Deploy
1. Click "Create Web Service"
2. Wait 5-10 minutes for first deployment

### Step 4: Get Your URL
1. Once deployed, you'll see a URL like: `your-app.onrender.com`
2. Copy this URL

### Step 5: Update Widget
Same as Railway - replace `YOUR-SERVER-URL.com` with your Render URL

---

## 📝 Before Deploying: Configuration Files

✅ **Already Done!** Your deployment files are ready:

1. **railway.json** - Railway deployment config (created)
2. **Procfile** - Alternative deployment config (created)
3. **runtime.txt** - Python version (created)
4. **main.py** - Already updated for production (uses `$PORT`)

**No Ollama installation needed** - Groq runs in the cloud via API!

---

## ✅ Quick Checklist

- [ ] Sign up for Railway or Render
- [ ] Connect GitHub repository
- [ ] Deploy the app
- [ ] Get your public URL
- [ ] Update `COPY_PASTE_READY.html` with the URL
- [ ] Test the widget
- [ ] Add to Canva!

---

## 🆘 Need Help?

If you get stuck:
1. Make sure `requirements.txt` has all dependencies
2. Check that `main.py` is in the root folder
3. Verify the deployment logs for errors
4. Test the API endpoint: `https://your-url.com/api/chat`

---

## 💡 Pro Tip

After deployment, test your server:
```bash
curl https://your-url.com/api/chat -X POST -H "Content-Type: application/json" -d '{"message":"hello","session_id":"test"}'
```

If you get a response, it's working! ✅

