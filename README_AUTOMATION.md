# AI Book Assistant - Complete Automation System

This repository contains a fully automated AI Book Assistant system for the "Physical AI & Humanoid Robotics for Everyone" book.

## System Architecture

### Backend Components
- **FastAPI Server**: Main API server handling requests
- **RAG Pipeline**: Retrieval-Augmented Generation with Qdrant vector store
- **Audio Processing**: STT and TTS capabilities
- **Language Detection**: Automatic language detection and translation
- **MCP Integration**: Model Context Protocol for enhanced functionality

### Frontend Components
- **Docusaurus Integration**: Book content management
- **Floating AI Assistant**: Interactive chat interface
- **Voice Support**: Speech input and output
- **Translation**: Real-time multilingual support
- **Hover Dictionary**: Contextual definitions

## Installation & Setup

### Prerequisites
- Python 3.8+
- Node.js 18+
- pip
- npm

### Quick Start

#### 1. Backend Setup
```bash
# Install backend dependencies
pip install -r backend/requirements.txt

# Run database setup and content ingestion
python setup_backend.py --all
```

#### 2. Frontend Setup
```bash
# Install frontend dependencies
npm install

# Start development server
npm start
```

### Automated Deployment

#### Unix/Linux/Mac
```bash
# Run full setup automatically
./deploy.sh all
```

#### Windows
```cmd
# Run full setup automatically
deploy.bat all
```

## Configuration

### Environment Variables
Create a `.env` file in the root directory:

```env
BACKEND_URL=http://localhost:8000
OPENAI_API_KEY=your_openai_api_key_here
QDRANT_URL=http://localhost:6333
```

### System Components

#### RAG Pipeline
- Uses Qdrant vector database for document storage
- Sentence transformers for embedding generation
- Automatic content chunking and indexing

#### MCP (Model Context Protocol)
- Context7 MCP: Standardized context exchange
- Filesystem MCP: File access protocols
- Browser MCP: Web browsing capabilities

#### Voice System
- Speech-to-Text using Whisper
- Text-to-Speech with male/female voice options
- Automatic language detection

#### Translation System
- Automatic language detection
- Real-time translation between multiple languages
- Fallback dictionary for offline mode

## API Endpoints

- `POST /ask` - Main Q&A endpoint
- `POST /voice` - Voice processing
- `POST /translate` - Text translation
- `POST /rag-search` - Direct RAG search
- `POST /stt` - Speech-to-text conversion
- `GET /health` - Health check

## Deployment

### Backend Deployment (Render)
The system includes a `render.yaml` for easy deployment to Render:

```yaml
services:
  - type: web
    name: ai-book-assistant-backend
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: uvicorn backend.main:app --host 0.0.0.0 --port $PORT
```

### Frontend Deployment (Vercel)
The system includes `vercel.json` for deployment to Vercel:

```json
{
  "version": 2,
  "name": "ai-book-assistant-frontend",
  "framework": "docusaurus"
}
```

## Automation Scripts

### `scripts/auto_ingest.py`
Automatically processes book content and ingests it into the RAG system.

### `scripts/auto_reindex.py`
Removes old content and re-indexes updated content.

### `scripts/auto_clean.py`
Cleans up temporary files and optimizes storage.

### `setup_backend.py`
Complete backend setup script with multiple options:
- `--install`: Install dependencies
- `--ingest`: Run content ingestion
- `--start`: Start server
- `--all`: Run all steps

## Features

### Multilingual Support
- Automatic language detection
- Real-time translation
- Voice input/output in multiple languages
- User language preference persistence

### Voice Capabilities
- Speech-to-text input
- Text-to-speech output with male/female voices
- Automatic voice parameter adjustment
- Real-time audio processing

### AI-Powered Assistance
- Context-aware responses
- Book content integration
- Summarization capabilities
- Example generation
- Concept explanation

### Interactive Learning
- Hover dictionary for difficult terms
- Summarize/Explain/Examples buttons
- Voice-activated learning
- Multimodal interaction

## Architecture Components

### Backend Structure
```
backend/
├── main.py                 # FastAPI application entry point
├── rag/                    # RAG pipeline components
│   └── rag_pipeline.py     # Vector storage and search
├── audio/                  # Audio processing
│   └── voice_handler.py    # STT/TTS processing
├── utils/                  # Utility functions
│   ├── language_detector.py # Language detection
│   └── translator.py       # Translation utilities
└── requirements.txt        # Python dependencies
```

### Frontend Integration
```
src/
├── components/
│   ├── AIAssistant.jsx     # Main AI assistant component
│   └── AIAssistant.css     # Styling for assistant
├── theme/
│   └── Root.js             # Global theme wrapper
└── plugins/
    └── environment-variables-injector/ # Env var injection
```

## Development

### Running in Development Mode
```bash
# Terminal 1: Start backend
cd backend
uvicorn main:app --reload

# Terminal 2: Start frontend
npm start
```

### Running Tests
```bash
# Backend tests
python -m pytest backend/tests/

# Frontend tests
npm run test
```

## Troubleshooting

### Common Issues
1. **Backend not connecting**: Ensure `BACKEND_URL` is set correctly in environment
2. **Qdrant connection**: Verify Qdrant server is running on port 6333
3. **Voice features not working**: Check browser supports Web Speech APIs
4. **Translation errors**: Verify language detection is working properly

### Logging
- Backend logs are available in the console
- Frontend logs can be viewed in browser developer tools

## Security

- Input validation on all endpoints
- Rate limiting for API requests
- Sanitization of user input
- Secure environment variable handling

## Performance

- Vector search optimization
- Caching for frequent queries
- Efficient content chunking
- Asynchronous processing

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes
4. Test functionality
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.