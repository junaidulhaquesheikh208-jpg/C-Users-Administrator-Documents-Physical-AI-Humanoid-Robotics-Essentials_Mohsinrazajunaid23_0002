# Deploy Physical AI & Humanoid Robotics Textbook to Netlify

## Overview

This guide will help you deploy the Physical AI & Humanoid Robotics textbook to Netlify. The project contains comprehensive content on Physical AI, robotics, and embodied intelligence with AI-powered features.

## Prerequisites

- A GitHub account
- A Netlify account (sign up at https://app.netlify.com)
- The project code on your local machine

## Method 1: Deploy via GitHub (Recommended)

### Step 1: Create or Update GitHub Repository

1. Navigate to the project root directory:
   ```bash
   cd "Physical AI & Humanoid Robotics — Essentials_Mohsinrazajunaid23_0001"
   ```

2. If not already initialized, initialize git and create a repository:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: Physical AI & Humanoid Robotics Textbook"
   ```

3. Go to https://github.com/new to create a new repository (name it: `physical-ai-textbook`)

4. **DO NOT** initialize with README

5. After creating the repository, push your code:
   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/physical-ai-textbook.git
   git branch -M main
   git push -u origin main
   ```

### Step 2: Deploy on Netlify

1. Go to https://app.netlify.com/
2. Click **"New site from Git"**
3. Choose **"GitHub"** and authorize Netlify to access your GitHub account
4. Select your `physical-ai-textbook` repository
5. In the build settings, Netlify will automatically detect settings, but ensure:
   - **Build command**: `cd textbook-frontend && npm install && npm run build`
   - **Publish directory**: `textbook-frontend/build`
   - **Base directory**: `textbook-frontend`
6. Click **"Deploy site"**

**Done!** Netlify will build and deploy your site in 2-3 minutes.

Your live URL will be: `https://random-name-123.netlify.app`

## Method 2: Netlify CLI Deployment

### Step 1: Install Netlify CLI

```bash
npm install -g netlify-cli
```

### Step 2: Navigate to the Textbook Frontend Directory

```bash
cd "Physical AI & Humanoid Robotics — Essentials_Mohsinrazajunaid23_0001/textbook-frontend"
```

### Step 3: Login to Netlify

```bash
netlify login
```

This opens the browser for authentication.

### Step 4: Initialize and Deploy

```bash
# Build the site
npm run build

# Deploy to Netlify
netlify deploy --dir=build --prod
```

**Follow the prompts:**
1. Create & configure a new site? **Yes**
2. Team: **Select your team**
3. Site name: **Enter name** (e.g., `physical-ai-textbook`)
4. Configure as a single-page app? **Yes**

**Done!** Your site will be live at: `https://YOUR-SITE-NAME.netlify.app`

## Method 3: Deploy via Netlify Drop (Drag & Drop)

### Step 1: Build the Site Locally

```bash
cd "Physical AI & Humanoid Robotics — Essentials_Mohsinrazajunaid23_0001/textbook-frontend"
npm install
npm run build
```

This creates a `build/` folder in the textbook-frontend directory.

### Step 2: Deploy via Drag & Drop

1. Go to https://app.netlify.com/drop
2. Drag the `textbook-frontend/build` folder into the dropzone
3. **Done!** Site goes live instantly

**Limitation**: No automatic updates. You must rebuild and re-upload for changes.

## Project Structure for Deployment

The project contains two main documentation sites:
1. Main docs (modules 1-15) in the root `/docs` directory
2. Textbook frontend (parts 1-14) in the `/textbook-frontend` directory

For Netlify deployment, we use the `/textbook-frontend` directory which contains:
- The comprehensive Physical AI & Humanoid Robotics content in `/textbook-frontend/docs/physical-ai-modules/`
- All other AI development content in various parts
- Docusaurus configuration in `docusaurus.config.ts`
- Sidebar configuration in `sidebars.ts`

## Configuration Files

The Netlify configuration is set up in:
- `textbook-frontend/netlify.toml` with proper redirects and environment settings
- The configuration handles proper routing for Docusaurus single-page application behavior

## Troubleshooting

### Build Fails on Netlify

If you encounter build errors:
1. Check your site logs in the Netlify dashboard
2. Verify that you've selected the correct build command and publish directory
3. Make sure the `/textbook-frontend` directory has all necessary content

### Content Issues

The Physical AI content has been merged from the main `/docs` directory to `/textbook-frontend/docs/physical-ai-modules/` and is accessible through the sidebar under "Part 13: Physical AI & Humanoid Robotics".

### Route Issues

The site has proper SPA redirects configured in `netlify.toml` to handle client-side routing.

## Custom Domain (Optional)

1. In Netlify dashboard, go to **Domain settings** (under Site settings)
2. Click **"Add custom domain"**
3. Follow instructions to either:
   - Use a custom domain you own
   - Or change the Netlify subdomain (e.g., `physical-ai-textbook.netlify.app`)

## Post-Deployment

### Enable Analytics (Optional)

1. Netlify dashboard → **Site settings** → **Analytics**
2. Enable **Netlify Analytics** or integrate Google Analytics

### Set Up Continuous Deployment

Once connected to GitHub:
- Push code → Automatic deployment
- Pull requests → Deploy previews
- Branches → Branch deploys

### Monitor Builds

- **Build logs**: See detailed logs during build process
- **Deploy previews**: Test PR changes before going live
- **Rollback**: Instantly revert to previous version

## Final Checklist

- [ ] All 15 Physical AI modules are accessible in the navigation
- [ ] General AI development content (Parts 1-14) is accessible
- [ ] Images and assets load correctly
- [ ] Site is responsive on mobile devices
- [ ] Search functionality works
- [ ] Custom domain configured (optional)

## Your Live Site vs Local Development

**Local Development** (`cd textbook-frontend && npm start`):
- For development and testing
- Live reload on changes
- Runs on `http://localhost:3000`

**Netlify Production** (`https://your-site.netlify.app/`):
- For public access
- Optimized static build
- CDN delivery for fast loading
- HTTPS by default

## Need Help?

**Netlify Resources:**
- Documentation: https://docs.netlify.com/
- Community: https://answers.netlify.com/
- Status: https://status.netlify.com/

### Quick Commands:

```bash
# Check Netlify CLI version
netlify --version

# View site status
netlify status

# Open site in browser
netlify open

# View deploy logs
netlify build:logs
```

---

**Congratulations!** Your Physical AI & Humanoid Robotics textbook is now live on the internet! 🚀

The textbook features comprehensive content on Physical AI, robotics, and embodied intelligence with AI-powered educational features.