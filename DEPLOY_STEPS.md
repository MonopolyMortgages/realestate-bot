# 🚀 Deployment Steps - In Order

## ✅ Completed Steps

### Step 1: Install Groq SDK
- ✅ **DONE**: `pip3 install groq==0.9.0`
- ✅ Groq SDK installed successfully

### Step 2: Test Groq Integration
- ✅ **DONE**: `python3 test_groq.py`
- ✅ Test passed - Groq API working!
- ✅ Model updated to: `llama-3.3-70b-versatile`

---

## 📋 Next Steps: Deploy to Railway

### Step 3: Prepare GitHub Repository

**3.1: Initialize Git (if not done)**
```bash
cd realestate_bot
git init
```

**3.2: Add All Files**
```bash
git add .
```

**3.3: Commit**
```bash
git commit -m "Migrate to Groq Cloud API"
```

**3.4: Create GitHub Repository**
- Go to: https://github.com/new
- Create a new repository (name it: `realestate-bot` or similar)
- **Don't** initialize with README

**3.5: Push to GitHub**
```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

---

### Step 4: Deploy to Railway

**4.1: Sign Up/Login**
- Go to: https://railway.app
- Sign up with GitHub (easiest)

**4.2: Create New Project**
- Click "New Project"
- Select "Deploy from GitHub repo"
- Choose your repository

**4.3: Add Environment Variable**
- In Railway dashboard, go to your project
- Click "Variables" tab
- Add: `GROQ_API_KEY` = `your_groq_api_key_here`
- Railway will restart automatically

**4.4: Wait for Deployment**
- Railway will automatically:
  - Install dependencies from `requirements.txt`
  - Use `railway.json` for configuration
  - Start the server
- Wait 2-3 minutes

**4.5: Get Your URL**
- Once deployed, Railway will show your URL
- It will look like: `https://realestate-bot.up.railway.app`
- Or you can set a custom domain

---

### Step 5: Update Chat Widget

**5.1: Open Widget File**
- Open: `COPY_PASTE_READY.html`

**5.2: Update URL**
- Find: `YOUR-SERVER-URL.com`
- Replace with: Your Railway URL
  ```javascript
  const CHAT_API_URL = 'https://your-app.railway.app/api/chat';
  const CLEAR_API_URL = 'https://your-app.railway.app/api/clear';
  ```

**5.3: Add to Canva**
- Copy all code
- Paste into Canva's HTML embed
- Publish website

---

## ✅ Checklist

- [x] Step 1: Install Groq SDK
- [x] Step 2: Test Groq Integration
- [ ] Step 3: Push to GitHub
- [ ] Step 4: Deploy to Railway
- [ ] Step 5: Update Chat Widget
- [ ] Step 6: Test on Canva Website

---

## 🎯 Current Status

**Ready for:** Step 3 (GitHub setup)

**Next Action:** Initialize Git and push to GitHub

---

## 🆘 Need Help?

- GitHub setup: https://docs.github.com
- Railway docs: https://docs.railway.app
- Check `DEPLOYMENT_INSTRUCTIONS.md` for detailed guide

