# ✅ Canva Integration Checklist

## 📋 Pre-Integration Steps

### 1. Server URL Setup
- [ ] **Do you have a public server URL?**
  - If NO: You need to deploy your server first (Heroku, Railway, Render, etc.)
  - If YES: Write it down here: `___________________________`

### 2. Server Configuration
- [ ] Server is running and accessible
- [ ] CORS is enabled (already done in `main.py`)
- [ ] Server responds to `/api/chat` endpoint
- [ ] Server uses HTTPS (required for production)

### 3. File Preparation
- [ ] Open `COPY_PASTE_READY.html`
- [ ] Replace `YOUR-SERVER-URL.com` with your actual URL
- [ ] Save the file

---

## 🎯 Integration Steps

### Step 1: Update the URL
1. Open `realestate_bot/COPY_PASTE_READY.html`
2. Find line 265-266:
   ```javascript
   const CHAT_API_URL = 'https://YOUR-SERVER-URL.com/api/chat';
   ```
3. Replace `YOUR-SERVER-URL.com` with your actual server URL
4. Save the file

### Step 2: Copy the Code
1. Open `COPY_PASTE_READY.html` in a text editor
2. Select ALL (Ctrl+A or Cmd+A)
3. Copy (Ctrl+C or Cmd+C)

### Step 3: Add to Canva
1. Open your Canva website editor
2. Go to the page where you want the chat
3. Click **"Apps"** in the left sidebar
4. Search for **"HTML"** or **"Embed"**
5. Click **"Add HTML"** or **"Add Embed"**
6. Paste the code (Ctrl+V or Cmd+V)
7. Click **"Save"** or **"Done"**

### Step 4: Publish
1. Click **"Publish"** on your Canva website
2. Visit your published website
3. Look for the chat button (💬) in the bottom right corner

---

## 🧪 Testing

After publishing, test these:

- [ ] Chat button appears in bottom right
- [ ] Clicking button opens chat window
- [ ] Can type and send messages
- [ ] Receives AI responses
- [ ] Links are clickable
- [ ] Works on mobile device

---

## ❌ Troubleshooting

**Problem: Chat button doesn't appear**
- Solution: Make sure you pasted ALL the code
- Check browser console (F12) for errors

**Problem: "Failed to fetch" error**
- Solution: Check your server URL is correct
- Make sure server is running and accessible
- Verify CORS is enabled

**Problem: Chat window doesn't open**
- Solution: Check browser console for JavaScript errors
- Try a different browser

---

## 📞 Need Help?

If you're stuck:
1. Check `SUPER_SIMPLE_GUIDE.txt` for basic steps
2. Check `SIMPLE_INSTRUCTIONS.md` for detailed help
3. Verify your server URL is correct
4. Make sure your server is deployed and running

---

## 🎉 Success!

Once everything works:
- Your chat widget is live on your Canva website
- Users can click the button to chat
- All features are working (links, formatting, etc.)

