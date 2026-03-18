# YouTube Ringtone Converter - Deployment Guide

This guide explains how to deploy the YouTube Ringtone Converter using Cloudflare Pages (frontend) and Railway (backend).

## Architecture Overview

```
Frontend (Cloudflare Pages)  ←→  Backend (Railway)
├── Static HTML/CSS/JS            ├── Express.js server
├── User interface                ├── yt-dlp integration
└── API calls to Railway          ├── FFmpeg processing
                                  └── File downloads
```

## Prerequisites

- [Cloudflare](https://dash.cloudflare.com/) account
- [Railway](https://railway.app/) account
- [Git](https://git-scm.com/) installed
- [Wrangler CLI](https://developers.cloudflare.com/workers/wrangler/install-and-update/) (optional)

## Step 1: Deploy Backend to Railway

### 1.1 Create Railway Project

1. Go to [Railway](https://railway.app/) and sign in
2. Click "New Project"
3. Select "Deploy from GitHub repo"
4. Connect your GitHub account and select this repository
5. Railway will automatically detect Node.js and deploy

### 1.2 Configure Environment Variables

In Railway dashboard, go to your project settings and add:

```
NODE_ENV=production
PORT=3000
FRONTEND_URL=https://your-app.pages.dev
```

### 1.3 Get Your Railway App URL

After deployment, Railway provides a URL like:
`https://your-app-name.railway.app`

**Save this URL - you'll need it for the frontend!**

## Step 2: Deploy Frontend to Cloudflare Pages

### 2.1 Update Frontend Configuration

1. Edit `frontend/index.html`
2. Replace `'https://your-railway-app.railway.app'` with your actual Railway URL:

```javascript
const API_BASE_URL = window.location.hostname === 'localhost'
    ? 'http://localhost:3000'
    : 'https://YOUR-ACTUAL-RAILWAY-APP.railway.app';  // ← Update this
```

### 2.2 Deploy to Cloudflare Pages

#### Option A: Using Cloudflare Dashboard

1. Go to [Cloudflare Dashboard](https://dash.cloudflare.com/)
2. Navigate to "Pages"
3. Click "Create a project"
4. Connect to Git and select your repository
5. Configure build settings:
   - **Framework preset**: None
   - **Build command**: (leave empty)
   - **Build output directory**: `frontend`
6. Click "Save and Deploy"

#### Option B: Using Wrangler CLI

```bash
# Install Wrangler (if not installed)
npm install -g wrangler

# Login to Cloudflare
wrangler login

# Deploy frontend
wrangler pages publish frontend --project-name youtube-ringtone-converter
```

### 2.3 Configure Custom Domain (Optional)

In Cloudflare Pages dashboard:
1. Go to your project
2. Click "Custom domains"
3. Add your domain and follow DNS setup instructions

## Step 3: Update CORS Configuration

1. Go back to your Railway project
2. Update the environment variable:

```
FRONTEND_URL=https://your-actual-pages-url.pages.dev
```

3. Redeploy Railway app if needed

## Step 4: Test the Deployment

1. Visit your Cloudflare Pages URL
2. Try converting a YouTube video
3. Check that:
   - Validation works
   - Conversion completes
   - Download link functions

## Environment Variables Summary

### Railway (Backend)
```
NODE_ENV=production
PORT=3000
FRONTEND_URL=https://your-app.pages.dev
```

### Frontend (No env vars needed)
- API URL is configured in `index.html`

## Monitoring and Logs

### Railway Logs
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login and view logs
railway login
railway logs
```

### Cloudflare Pages Logs
- Available in Cloudflare Dashboard under Pages > Your Project > Functions

## Troubleshooting

### Common Issues

1. **CORS Errors**
   - Check `FRONTEND_URL` matches your Cloudflare Pages URL
   - Ensure both HTTP and HTTPS URLs are allowed

2. **yt-dlp/FFmpeg Not Found**
   - Railway automatically installs these via `nixpacks.toml`
   - Check deployment logs for installation errors

3. **Download Links Not Working**
   - Ensure download URLs use full Railway app URL
   - Check file cleanup timing (5 minutes default)

### Debug Steps

1. Check Railway app health: `https://your-app.railway.app/health`
2. Test API endpoints directly: `https://your-app.railway.app/api/validate-url`
3. View Railway deployment logs
4. Check browser console for frontend errors

## File Structure

```
youtube-ringtone-converter/
├── frontend/
│   └── index.html          # Cloudflare Pages frontend
├── server.js               # Railway backend
├── package.json            # Node.js dependencies
├── railway.toml            # Railway configuration
├── nixpacks.toml           # System dependencies
└── DEPLOYMENT.md           # This file
```

## Cost Estimates

- **Cloudflare Pages**: Free tier (500 builds/month)
- **Railway**: ~$5-20/month (depending on usage)

## Security Notes

- CORS properly configured for cross-origin requests
- No API keys or secrets in frontend code
- File cleanup after downloads
- Compliance checking for copyright protection

## Support

If you encounter issues:
1. Check Railway and Cloudflare status pages
2. Review deployment logs
3. Test with simple YouTube videos first
4. Ensure all URLs are updated correctly