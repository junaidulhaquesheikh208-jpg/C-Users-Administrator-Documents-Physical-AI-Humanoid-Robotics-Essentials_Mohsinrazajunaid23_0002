#!/usr/bin/env python3
"""
AI Book Assistant Backend Startup Script
This script starts the backend server with proper service initialization
"""

import asyncio
import subprocess
import sys
import os
from pathlib import Path
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

def check_dependencies():
    """Check if required dependencies are installed"""
    logger.info("Checking required dependencies...")
    
    # Check if Python is available
    if sys.version_info < (3, 8):
        logger.error("Python 3.8 or higher is required")
        return False
    
    # Check for required packages
    required_packages = [
        "fastapi",
        "uvicorn", 
        "qdrant-client",
        "transformers",
        "torch"
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package.replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        logger.error(f"Missing required packages: {missing_packages}")
        logger.info(f"Run: pip install -r backend/requirements.txt")
        return False
    
    logger.info("All dependencies are available")
    return True

def install_requirements():
    """Install backend requirements if not already installed"""
    logger.info("Installing backend requirements...")
    
    req_file = Path("backend/requirements.txt")
    if not req_file.exists():
        logger.error(f"Requirements file not found: {req_file}")
        return False
    
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", str(req_file)])
        logger.info("Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        logger.error(f"Failed to install requirements: {e}")
        return False

async def start_backend_server():
    """Start the backend server"""
    logger.info("Starting backend server...")
    
    try:
        import uvicorn
        from backend.main import app
        
        # Get port from environment or use default
        port = int(os.getenv("PORT", 8000))
        
        logger.info(f"Backend server starting on port {port}")
        logger.info("Access the API at: http://localhost:8000")
        logger.info("API documentation at: http://localhost:8000/docs")
        
        # Run the server
        config = uvicorn.Config(
            app,
            host="0.0.0.0",
            port=port,
            log_level="info",
            reload=True  # Enable auto-reload for development
        )
        
        server = uvicorn.Server(config)
        await server.serve()
        
    except KeyboardInterrupt:
        logger.info("Server stopped by user")
    except Exception as e:
        logger.error(f"Error starting server: {e}")
        raise

async def initialize_services():
    """Initialize all backend services"""
    logger.info("Initializing backend services...")
    
    try:
        # Import and initialize services
        from backend.rag.rag_service import RAGService
        from backend.audio.audio_service import AudioService
        from backend.utils.translation_service import TranslationService
        
        # Initialize RAG service
        rag_service = RAGService()
        await rag_service.initialize()
        logger.info("✓ RAG service initialized")
        
        # Initialize Audio service
        audio_service = AudioService()
        await audio_service.initialize()
        logger.info("✓ Audio service initialized")
        
        # Initialize Translation service
        translation_service = TranslationService()
        await translation_service.initialize()
        logger.info("✓ Translation service initialized")
        
        # Verify all services are healthy
        rag_healthy = await rag_service.health_check()
        audio_healthy = await audio_service.health_check()
        translation_healthy = await translation_service.health_check()
        
        if not all([rag_healthy, audio_healthy, translation_healthy]):
            logger.warning("Some services are not healthy")
        
        logger.info("All services initialized successfully")
        return True
        
    except Exception as e:
        logger.error(f"Error initializing services: {e}")
        return False

async def main():
    """Main startup function"""
    logger.info("🚀 Starting AI Book Assistant Backend...")
    
    # Check dependencies
    if not check_dependencies():
        logger.error("Dependency check failed")
        return False
    
    # Install requirements if needed
    if not install_requirements():
        logger.error("Requirement installation failed")
        return False
    
    # Initialize services
    if not await initialize_services():
        logger.error("Service initialization failed")
        return False
    
    # Start the backend server
    await start_backend_server()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        logger.info("Application stopped by user")
    except Exception as e:
        logger.error(f"Application error: {e}")
        sys.exit(1)