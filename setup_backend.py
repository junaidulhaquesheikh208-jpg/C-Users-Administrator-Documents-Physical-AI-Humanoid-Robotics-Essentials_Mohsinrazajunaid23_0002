#!/usr/bin/env python3
"""
Setup script for the AI Book Assistant backend
This script automates the setup of the backend services
"""

import os
import sys
import subprocess
import asyncio
import argparse
from pathlib import Path

def install_backend_requirements():
    """Install backend Python requirements"""
    print("Installing backend requirements...")
    
    backend_path = Path("backend")
    if not backend_path.exists():
        print("Backend directory not found!")
        return False
    
    requirements_path = backend_path / "requirements.txt"
    if not requirements_path.exists():
        print("Backend requirements.txt not found!")
        return False
    
    try:
        # Install requirements
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(requirements_path)], check=True)
        print("Backend requirements installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error installing backend requirements: {e}")
        return False

def run_ingestion():
    """Run the auto ingestion script"""
    print("Running content ingestion...")
    
    try:
        # Run the auto ingestion script
        result = subprocess.run([sys.executable, "scripts/auto_ingest.py"], 
                              capture_output=True, text=True, check=True)
        print("Ingestion completed successfully!")
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"Error running ingestion: {e}")
        print(e.stderr)
        return False

def start_backend_server():
    """Start the backend server"""
    print("Starting backend server...")
    
    try:
        # Start the FastAPI server
        subprocess.run([sys.executable, "-m", "uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8000"], 
                      check=True)
    except subprocess.CalledProcessError as e:
        print(f"Error starting backend server: {e}")
        return False

def main():
    parser = argparse.ArgumentParser(description="Setup AI Book Assistant Backend")
    parser.add_argument("--install", action="store_true", help="Install backend requirements")
    parser.add_argument("--ingest", action="store_true", help="Run content ingestion")
    parser.add_argument("--start", action="store_true", help="Start backend server")
    parser.add_argument("--all", action="store_true", help="Run all setup steps")
    
    args = parser.parse_args()
    
    success = True
    
    if args.all or args.install:
        print("\n" + "="*50)
        print("INSTALLING BACKEND REQUIREMENTS")
        print("="*50)
        success &= install_backend_requirements()
    
    if success and (args.all or args.ingest):
        print("\n" + "="*50)
        print("RUNNING CONTENT INGESTION")
        print("="*50)
        success &= run_ingestion()
    
    if success and (args.all or args.start):
        print("\n" + "="*50)
        print("STARTING BACKEND SERVER")
        print("="*50)
        start_backend_server()  # This will block and run the server
    
    if not success:
        print("\nSetup failed. Please check the errors above.")
        sys.exit(1)
    elif not (args.all or args.start):  # Only print success if we're not starting the server
        print("\nSetup completed successfully!")

if __name__ == "__main__":
    main()