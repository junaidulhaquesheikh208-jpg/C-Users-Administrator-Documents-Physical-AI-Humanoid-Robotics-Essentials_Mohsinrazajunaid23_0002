# Vercel Deployment Guide for Docusaurus Frontend

## Prerequisites

Before deploying, ensure you have:
1. Deployed your backend to Render (or another platform) and have the public URL
2. The `build` folder generated from running `npm run build` in the Docusaurus project

## Step-by-Step Deployment Instructions

### Option 1: Using the Vercel Dashboard

1. **Sign in to Vercel**
   - Go to https://vercel.com
   - Sign up or log in to your account

2. **Create a New Project**
   - Click on "Add New..." and select "Project"
   - Connect to your GitHub/GitLab account
   - Select the repository containing your Docusaurus site

3. **Configure the Project**
   - **Framework Preset**: Select "Docusaurus" or "Other"
   - **Root Directory**: If your site is in a subdirectory, specify the path
   - **Build and Output Settings** (should be auto-detected):
     - Build Command: `npm run build`
     - Output Directory: `build`
     - Install Command: `npm install`

4. **Set Environment Variables**
   - Add the following environment variable:
     - Key: `REACT_APP_BACKEND_URL`
     - Value: Your deployed backend URL (e.g., `https://my-rag-backend.onrender.com`)

5. **Deploy**
   - Click "Deploy"
   - Vercel will install dependencies and build your site
   - Monitor the deployment logs for any errors

### Option 2: Using Vercel CLI

1. **Install Vercel CLI**
   ```bash
   npm i -g vercel
   ```

2. **Navigate to your project directory**
   ```bash
   cd C:\Users\SA TRADER\Desktop\Jamshed_hackathon_0001\writing-ai-based-book
   ```

3. **Deploy the project**
   ```bash
   vercel
   ```
   - Follow the prompts to link to your Git repository or deploy directly
   - Set the project name
   - Set the build scope
   - Configure environment variables when prompted

### Option 3: Deploy Pre-built Static Site

If you already have a `build` folder and want to deploy it directly:

1. **Go to Vercel dashboard** and create a new project
2. **Select "Upload Directory"**
3. **Upload the entire `build` folder**
4. **Add the environment variable** `REACT_APP_BACKEND_URL` with your backend URL
5. **Complete the deployment**

## Environment Variables Setup

### Required Environment Variables

- `REACT_APP_BACKEND_URL`: The URL of your deployed backend service
  - Example: `https://your-rag-backend.onrender.com`
  - Default (if not set): `http://localhost:8000` (for local development)

### How to Add Environment Variables in Vercel

1. Go to your project dashboard
2. Navigate to Settings → Environment Variables
3. Click "Add" to add a new environment variable
4. Enter the Key and Value as specified above
5. Click "Add Environment Variable"
6. Re-deploy your project for changes to take effect

## Configuration Files

This project includes a `vercel.json` file that configures proper routing for the Docusaurus SPA (Single Page Application) behavior.

## Post-Deployment Verification

After deployment:

1. **Visit your site URL** provided by Vercel
2. **Test the ChatBox functionality** by submitting a query
3. **Open browser developer tools** and check the Network tab for API calls
4. **Verify the chat responses** are coming from your backend
5. **Test navigation** to ensure all links work properly

## Custom Domain (Optional)

To use a custom domain:

1. Go to your project settings in the Vercel dashboard
2. Navigate to "Domains"
3. Add your custom domain
4. Follow the instructions to configure DNS settings
5. Vercel will handle SSL certificate setup automatically

## Performance Optimization

- Vercel automatically optimizes your Docusaurus site
- Images are automatically optimized
- Assets are served via CDN for faster loading
- Server-side rendering is handled automatically

## Troubleshooting

### Common Issues

**API calls failing**: Verify that the `REACT_APP_BACKEND_URL` environment variable is correctly set

**Static assets not loading**: Check the Docusaurus configuration in `docusaurus.config.js`

**404 errors on page refresh**: The `vercel.json` file handles this with proper rewrites

### Debugging Steps

1. Check browser console for JavaScript errors
2. Inspect Network tab to see API requests
3. Verify environment variables are set correctly
4. Confirm your backend service is accessible and running
5. Make sure CORS is properly configured in your backend

## Scaling Considerations

- Vercel's free tier provides excellent performance for most use cases
- Global CDN ensures fast loading worldwide
- Automatic scaling handles traffic increases