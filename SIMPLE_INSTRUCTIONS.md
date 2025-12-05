# Simple Instructions: Add Chat to Your Canva Website

## 📋 What You Need
- Your Canva website
- The file `chat_widget.html` (already created for you)

---

## 🎯 Step-by-Step (5 Minutes)

### Step 1: Open the Widget File
1. Go to your project folder: `realestate_bot`
2. Open `chat_widget.html` in any text editor (Notepad, TextEdit, etc.)

### Step 2: Find and Change the URL
1. Press `Ctrl+F` (or `Cmd+F` on Mac)
2. Search for: `localhost:8001`
3. You'll see this line:
   ```
   const CHAT_API_URL = 'http://localhost:8001/api/chat';
   ```
4. **Replace it with your website's server URL:**
   ```
   const CHAT_API_URL = 'https://your-website.com/api/chat';
   ```
   *(Change `your-website.com` to where your server is hosted)*

5. Also find and change this line:
   ```
   const CLEAR_API_URL = 'http://localhost:8001/api/clear';
   ```
   To:
   ```
   const CLEAR_API_URL = 'https://your-website.com/api/clear';
   ```

### Step 3: Copy ALL the Code
1. In `chat_widget.html`, press `Ctrl+A` (or `Cmd+A` on Mac) to select everything
2. Press `Ctrl+C` (or `Cmd+C` on Mac) to copy

### Step 4: Add to Canva
1. **Open your Canva website editor**
2. Click on the page where you want the chat
3. Look for **"Apps"** in the left sidebar
4. Search for **"HTML"** or **"Embed"**
5. Click **"Add HTML"** or **"Add Embed"**
6. A box will appear - **paste** the code you copied (`Ctrl+V` or `Cmd+V`)
7. Click **"Done"** or **"Save"**

### Step 5: Publish
1. Click **"Publish"** on your Canva website
2. Done! ✅

---

## ✅ That's It!

The chat button will appear in the **bottom right corner** of your website.

---

## 🧪 Test It
1. Visit your published Canva website
2. Look for a chat button (💬) in the bottom right
3. Click it - a chat window should open
4. Type "hello" and send it
5. You should get a response!

---

## ❓ Common Questions

**Q: I don't see the chat button?**
- Make sure you pasted ALL the code
- Check if your website is published
- Try refreshing the page

**Q: It says "Failed to fetch"?**
- Make sure you changed `localhost:8001` to your real server URL
- Make sure your server is running and accessible online

**Q: Where do I find my server URL?**
- If you're using a hosting service (like Heroku, Railway, etc.), they give you a URL
- It should look like: `https://your-app-name.herokuapp.com` or similar
- Ask your developer if you're not sure

**Q: Can I change the button color?**
- Yes! In the code, search for `#4facfe` and `#00f2fe`
- Replace with your brand colors (like `#FF5733` for orange)

**Q: Can I change the button icon?**
- Yes! Search for `💬` in the code
- Replace with any emoji you like: `💭`, `📞`, `✉️`, etc.

---

## 📞 Need Help?
- Check the browser console (press F12) for errors
- Make sure all code was copied correctly
- Verify your server URL is correct

---

## 🎨 Quick Customizations

**Change button position to bottom-left:**
Search for `right: 20px` and change to `left: 20px`

**Make chat auto-open:**
At the very bottom of the code, find:
```javascript
// setTimeout(() => openChat(), 2000);
```
Remove the `//` to make it:
```javascript
setTimeout(() => openChat(), 2000);
```

---

That's all! Your chat widget is ready! 🎉

