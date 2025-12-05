# How to Add AI-mortization Chat Widget to Your Canva Website

## Step-by-Step Guide

### Option 1: Using Canva's HTML Embed Feature (Recommended)

1. **Export the Chat Widget Code**
   - Open `chat_widget.html` in a text editor
   - Copy the entire contents (from `<!DOCTYPE html>` to `</html>`)

2. **In Your Canva Website Editor:**
   - Click on the page where you want the chat widget
   - Go to **Apps** → Search for **"HTML"** or **"Embed"**
   - Add the HTML embed element to your page
   - Paste the entire HTML code into the embed box

3. **Update the API URL:**
   - Find this line in the code:
     ```javascript
     const CHAT_API_URL = 'http://localhost:8001/api/chat';
     ```
   - Replace with your production server URL:
     ```javascript
     const CHAT_API_URL = 'https://your-domain.com/api/chat';
     const CLEAR_API_URL = 'https://your-domain.com/api/clear';
     ```

4. **Publish your website** - The chat button will appear in the bottom right corner!

---

### Option 2: Using Custom Code Section (If Available)

1. **In Canva Website Settings:**
   - Go to **Settings** → **Custom Code**
   - Add the following code in the **Footer** section:

```html
<!-- AI-mortization Chat Widget -->
<div id="ai-mortization-widget">
    <!-- Copy the entire content from chat_widget.html here -->
</div>
```

2. **Update API URLs** (same as Option 1)

---

### Option 3: External Script Method (Advanced)

1. **Host the widget file** on your server or a CDN
2. **Add this script tag** to your Canva site's custom code:

```html
<script src="https://your-domain.com/chat_widget.js"></script>
```

---

## Important Configuration Steps

### 1. Update Server URL

Before deploying, you MUST update the API URL in the widget:

```javascript
// Change from:
const CHAT_API_URL = 'http://localhost:8001/api/chat';

// To your production URL:
const CHAT_API_URL = 'https://your-domain.com/api/chat';
const CLEAR_API_URL = 'https://your-domain.com/api/clear';
```

### 2. Enable CORS on Your Server

Your FastAPI server needs to allow requests from your Canva website domain. Update `main.py`:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://your-canva-site.com",  # Your Canva website URL
        "https://*.canva.com",          # Canva's domain
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

### 3. Deploy Your Backend

Make sure your FastAPI server is:
- ✅ Running on a public URL (not localhost)
- ✅ Accessible via HTTPS
- ✅ CORS configured correctly

---

## Customization Options

### Change Chat Button Color

Find this in the CSS:
```css
background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
```

Change to your brand colors:
```css
background: linear-gradient(135deg, #your-color-1 0%, #your-color-2 100%);
```

### Change Chat Button Icon

Find this in the HTML:
```html
<button id="chat-button">💬</button>
```

Replace `💬` with:
- `💬` - Chat bubble
- `💭` - Thought bubble
- `📞` - Phone
- `✉️` - Email
- Or any emoji/icon you prefer

### Change Widget Position

To move the button to bottom-left:
```css
#ai-mortization-widget {
    right: auto;
    left: 20px;
}
```

### Auto-Open Chat on Page Load

Uncomment this line at the bottom of the script:
```javascript
// setTimeout(() => openChat(), 2000);
```

Change to:
```javascript
setTimeout(() => openChat(), 2000); // Opens after 2 seconds
```

---

## Testing Checklist

Before going live:

- [ ] Chat button appears in bottom right
- [ ] Clicking button opens chat window
- [ ] Can type and send messages
- [ ] Receives AI responses
- [ ] Links are clickable
- [ ] Works on mobile devices
- [ ] CORS is configured correctly
- [ ] API URL is updated to production

---

## Troubleshooting

### Chat button doesn't appear
- Check if HTML embed is properly added
- Verify the code is in the Footer or page-level embed
- Check browser console for errors

### "Failed to fetch" error
- Verify API URL is correct
- Check CORS settings on server
- Ensure server is accessible from internet

### Chat window doesn't open
- Check browser console for JavaScript errors
- Verify all HTML/CSS/JS is included
- Try in a different browser

---

## Support

If you need help:
1. Check browser console (F12) for errors
2. Verify server is running and accessible
3. Test API endpoint directly: `curl https://your-domain.com/api/chat`

---

## Example Production Setup

```javascript
// Production configuration
const CHAT_API_URL = 'https://api.yourdomain.com/api/chat';
const CLEAR_API_URL = 'https://api.yourdomain.com/api/clear';
```

Make sure your server at `api.yourdomain.com`:
- Has SSL certificate (HTTPS)
- Allows CORS from your Canva site
- Is running the FastAPI server on port 8001 (or configure reverse proxy)

