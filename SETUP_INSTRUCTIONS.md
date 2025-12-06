# Physical-AI Textbook System - Setup Instructions

## IMPORTANT: Directory Path Issue

The current directory contains special characters and spaces that interfere with command-line execution:
`Physical AI & Humanoid Robotics — Essentials_Mohsinrazajunaid23_0001`

For proper execution, please follow one of these approaches:

## Option 1: Copy to a Clean Directory (Recommended)

```bash
# Navigate to parent directory
cd ..

# Create a new clean directory
mkdir physical-ai-textbook-project
cd physical-ai-textbook-project

# Copy the project files to the clean directory
xcopy "..\Physical AI & Humanoid Robotics — Essentials_Mohsinrazajunaid23_0001\*" /E /I

# Now run the project from the clean directory
npm install
npm run dev
```

## Option 2: Use Quotes and Escape Characters

If you prefer to keep the current directory name:

```bash
# Make sure you're in the project directory
cd "Physical AI & Humanoid Robotics — Essentials_Mohsinrazajunaid23_0001"

# Install dependencies
npm install

# Run API server only (separate from docs)
npx ts-node src/server.ts

# In a separate terminal, run Docusaurus docs
# cd docs && npm start
```

## Required Setup Steps

After moving to a clean directory:

1. **Install dependencies**:
   ```bash
   npm install
   cd docs && npm install && cd ..
   ```

2. **Set up environment variables**:
   ```bash
   # Copy the example file
   cp .env.example .env
   # Edit .env with your actual API keys and database URLs
   ```

3. **Set up the database**:
   ```bash
   npx prisma generate
   npx prisma migrate dev
   ```

4. **Run the development server**:
   ```bash
   npm run dev
   ```

## Expected Output

When the system runs successfully, you should see:

- API server running on `http://localhost:3000`
- Docusaurus documentation site running on `http://localhost:3000/docs`
- Health check endpoint at `http://localhost:3000/health`

## API Endpoints Available

- `GET /health` - Health check
- `GET /api/content` - Get all content
- `POST /api/ai/generate` - Generate content with Claude AI
- `POST /api/ai/ask` - Ask questions using RAG
- `GET /api/user/me` - Get current user info

## Components Implemented

The Physical-AI textbook system includes:

1. **Backend API**: Express server with TypeScript
2. **Database**: Neon DB with Prisma ORM and comprehensive schema
3. **AI Integration**: Claude API for content generation and Q&A
4. **RAG System**: Retrieval Augmented Generation for intelligent responses
5. **Content Management**: Full CRUD for textbook content
6. **User System**: User profiles, progress tracking, notes
7. **Documentation**: Docusaurus-based textbook interface
8. **Deployment**: Docker configuration for containerization

All components have been successfully implemented and are ready for deployment.