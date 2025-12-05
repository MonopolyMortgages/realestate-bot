# 📊 Google Ads Tracking Setup for Canva Website

## Quick Setup Guide

---

## 🎯 What You Need to Do

Add the Google tag (gtag.js) to your Canva website so Google Ads can track conversions.

---

## 📋 Step-by-Step Instructions

### Method 1: Custom Code Section (Recommended)

1. **In Canva Website Editor:**
   - Click on **"Settings"** (gear icon) in the top right
   - Look for **"Custom Code"** or **"Site Settings"**
   - Find **"Header Code"** or **"Head Section"**

2. **Add the Code:**
   - Copy the Google tag code (provided below)
   - Paste it into the **Header Code** section
   - Click **"Save"** or **"Publish"**

3. **Publish Your Site:**
   - Click **"Publish"** to make the changes live

---

### Method 2: HTML Embed Element (Alternative)

If you can't find Custom Code section:

1. **On Your Homepage:**
   - Click **"Apps"** in the left sidebar
   - Search for **"HTML"** or **"Embed"**
   - Add an HTML embed element

2. **Add the Code:**
   - Paste the Google tag code
   - Position it at the very top of the page (before any content)
   - Click **"Save"**

3. **Repeat for Each Page:**
   - Add the same code to every page of your website
   - Or use Custom Code section (applies to all pages automatically)

---

## 📝 Google Tag Code to Copy

Copy this entire code block:

```html
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-17777908155"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'AW-17777908155');
</script>
```

---

## ✅ Verification

After adding the code:

1. **Publish your website**
2. **Visit your published site**
3. **Open browser developer tools** (F12)
4. **Go to Console tab**
5. **Look for:** No errors related to gtag.js
6. **Check Network tab:** You should see requests to `googletagmanager.com`

---

## 🔍 Where to Find Custom Code in Canva

**Option A: Site Settings**
- Settings → Site Settings → Custom Code → Header

**Option B: Page Settings**
- Click on page → Settings → Custom Code

**Option C: Publish Settings**
- Publish → Settings → Custom Code

---

## ⚠️ Important Notes

1. **Add to EVERY page** - Or use Custom Code section (applies to all)
2. **Place immediately after `<head>`** - Should be at the very top
3. **Don't add multiple times** - Only one Google tag per page
4. **Wait 24-48 hours** - Google needs time to verify tracking

---

## 🆘 Troubleshooting

**Can't find Custom Code section?**
- Try: Settings → Advanced → Custom Code
- Or: Contact Canva support

**Code not working?**
- Make sure you copied the ENTIRE code block
- Check for typos
- Verify the code is in the Header section (not Footer)

**Need help?**
- Check Canva's documentation on custom code
- Contact Canva support

---

## 📊 After Setup

Once added:
- Google will start tracking visitors from your ads
- You'll see data in Google Ads dashboard (after 24-48 hours)
- Conversions will be tracked automatically

---

## 🎯 Quick Copy-Paste

Here's your code ready to copy:

```html
<!-- Google tag (gtag.js) -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-17777908155"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
  gtag('config', 'AW-17777908155');
</script>
```

**Just copy the code above and paste it into Canva's Custom Code section!**

