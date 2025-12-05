# 🚀 Deployment Instructions - Groq Integration

## Step-by-Step Deployment Guide

---

## STEP 1: Install Groq SDK

```bash
cd realestate_bot
pip install groq
```

Or install all dependencies:
```bash
pip install -r requirements.txt
```

---

## STEP 2: Update .env with Groq API Key

1. **Get your Groq API key:**
   - Go to: https://console.groq.com
   - Sign up or log in
   - Navigate to API Keys section
   - Create a new API key
   - Copy the key

2. **Add to .env file:**
   - Open `realestate_bot/.env`
   - Add or update this line:
   ```
   GROQ_API_KEY=your_groq_api_key_here
   ```
   - Replace `your_groq_api_key_here` with your actual key from console.groq.com
   - Save the file

---

## STEP 3: Test Groq Integration

Run the test to verify everything works:

```bash
python test_groq.py
```

**Expected output:**
```
🧪 Testing Groq API integration...
1. Testing greeting...
Response: 🏠💰🎯 Hello! I'm AI-mortization...
✅ Groq API integration successful!
```

If you see errors:
- ✅ Check Groq is installed: `pip install groq`
- ✅ Verify `.env` has `GROQ_API_KEY`
- ✅ Check your internet connection

---

## STEP 4: Deploy to Railway

### Option A: Deploy from GitHub (Recommended)

1. **Push to GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Add Groq integration"
   git remote add origin https://github.com/yourusername/your-repo.git
   git push -u origin main
   ```

2. **Connect to Railway:**
   - Go to: https://railway.app
   - Sign up/login with GitHub
   - Click "New Project"
   - Select "Deploy from GitHub repo"
   - Choose your repository
   - Railway will auto-detect and deploy!

3. **Add Environment Variable:**
   - In Railway dashboard, go to your project
   - Click "Variables" tab
   - Add: `GROQ_API_KEY` = `your_groq_api_key_here`
   - Railway will restart automatically

4. **Get Your URL:**
   - Railway will generate a URL like: `https://realestate-bot.up.railway.app`
   - Or you can set a custom domain in Settings

### Option B: Deploy via Railway CLI

```bash
# Install Railway CLI
npm i -g @railway/cli

# Login
railway login

# Initialize and deploy
railway init
railway up
```

---

## STEP 5: Update Chat Widget

Once deployed, update your Canva widget:

1. **Open:** `COPY_PASTE_READY.html`
2. **Find:** `YOUR-SERVER-URL.com`
3. **Replace with:** Your Railway URL
   ```
   const CHAT_API_URL = 'https://realestate-bot.up.railway.app/api/chat';
   const CLEAR_API_URL = 'https://realestate-bot.up.railway.app/api/clear';
   ```
4. **Save and add to Canva**

---

## ✅ Deployment Checklist

- [ ] Groq SDK installed (`pip install groq`)
- [ ] `.env` file has `GROQ_API_KEY`
- [ ] Test passes (`python test_groq.py`)
- [ ] Code pushed to GitHub
- [ ] Railway project created
- [ ] Environment variable added in Railway
- [ ] Deployment successful
- [ ] Widget updated with Railway URL
- [ ] Tested in browser

---

## 🎯 Your Bot URL

After deployment, your bot will be available at:

**https://realestate-bot.up.railway.app**

(Or your custom Railway domain)

---

## 🆘 Troubleshooting

### "ModuleNotFoundError: No module named 'groq'"
- Solution: Run `pip install groq`

### "GROQ_API_KEY not found"
- Solution: Check `.env` file has the key
- In Railway: Add `GROQ_API_KEY` in Variables tab

### "Deployment failed"
- Check Railway logs for errors
- Verify `railway.json` exists
- Ensure `requirements.txt` includes `groq==0.9.0`

### "Bot not responding"
- Check Railway logs
- Verify environment variable is set
- Test API endpoint: `curl https://your-url.railway.app/api/chat`

---

## 📊 Monitoring

After deployment:
- Check Railway dashboard for logs
- Monitor API usage at console.groq.com
- Test your bot URL in browser
- Test chat widget on Canva site

---

## 🎉 Success!

Once deployed:
- ✅ Your bot is live on Railway
- ✅ No Ollama needed (Groq runs in cloud)
- ✅ Fast responses (Groq is optimized)
- ✅ Ready for Google Ads traffic
- ✅ Can handle multiple concurrent users

---

## 📞 Need Help?

- Railway Docs: https://docs.railway.app
- Groq Docs: https://console.groq.com/docs
- Check deployment logs in Railway dashboard

