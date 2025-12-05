# Quick Start: Add Chat Widget to Canva Website

## 🚀 3 Simple Steps

### Step 1: Update the API URL

Open `chat_widget.html` and find this line (around line 200):

```javascript
const CHAT_API_URL = 'http://localhost:8001/api/chat';
```

**Change it to your production server URL:**
```javascript
const CHAT_API_URL = 'https://your-domain.com/api/chat';
const CLEAR_API_URL = 'https://your-domain.com/api/clear';
```

---

### Step 2: Add to Canva Website

**Option A: HTML Embed (Easiest)**
1. In Canva, go to your website page
2. Click **Apps** → Search **"HTML"** or **"Embed"**
3. Add the HTML embed element
4. Open `chat_widget.html` in a text editor
5. Copy **ALL** the code (Ctrl+A, Ctrl+C)
6. Paste into the Canva HTML embed box
7. Save and publish!

**Option B: Custom Code (If Available)**
1. In Canva Settings → **Custom Code**
2. Paste the entire `chat_widget.html` content in the **Footer** section
3. Save and publish!

---

### Step 3: Enable CORS on Your Server

Your server (`main.py`) already has CORS enabled, but if you need to restrict it:

```python
# In main.py, update allow_origins:
allow_origins=[
    "https://your-canva-site.com",  # Your Canva website
    "https://*.canva.com",           # Canva's domain
],
```

---

## ✅ That's It!

The chat button will appear in the **bottom right corner** of your Canva website.

---

## 🎨 Customization

### Change Button Color
In `chat_widget.html`, find:
```css
background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
```
Change to your brand colors!

### Change Button Icon
Find:
```html
<button id="chat-button">💬</button>
```
Replace `💬` with any emoji: `💭`, `📞`, `✉️`, etc.

### Auto-Open Chat
At the bottom of the script, uncomment:
```javascript
setTimeout(() => openChat(), 2000);
```

---

## 🐛 Troubleshooting

**Button doesn't appear?**
- Check browser console (F12) for errors
- Make sure all HTML/CSS/JS code is included

**"Failed to fetch" error?**
- Verify API URL is correct
- Check server is running and accessible
- Ensure CORS is enabled on server

**Need help?**
- Check `CANVA_INTEGRATION_GUIDE.md` for detailed instructions

