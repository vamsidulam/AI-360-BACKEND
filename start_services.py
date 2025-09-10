#!/usr/bin/env python3
"""
Startup script to run both FastAPI backend and Flask resume parser
"""

import os
import sys
import subprocess
import time
import signal
from pathlib import Path

def start_fastapi():
    """Start the FastAPI backend service"""
    print("🚀 Starting FastAPI Backend...")
    return subprocess.Popen([
        sys.executable, "-m", "uvicorn", "src.main:app", 
        "--reload", "--host", "0.0.0.0", "--port", "8000"
    ], cwd=".")

def start_resume_parser():
    """Start the Flask resume parser service"""
    print("🚀 Starting AI Resume Parser...")
    return subprocess.Popen([
        sys.executable, "start.py"
    ], cwd="./resume_parser")

def main():
    print("🎯 Starting AI Career Mentor Services...")
    print("=" * 50)
    
    # Start FastAPI backend
    fastapi_process = start_fastapi()
    time.sleep(2)  # Give it time to start
    
    # Start Flask resume parser
    resume_parser_process = start_resume_parser()
    time.sleep(2)  # Give it time to start
    
    print("\n" + "=" * 50)
    print("✅ Services Started Successfully!")
    print("📡 FastAPI Backend: http://localhost:8000")
    print("📡 AI Resume Parser: http://localhost:5000")
    print("📚 API Documentation: http://localhost:8000/docs")
    print("🔗 Health Check: http://localhost:5000/health")
    print("\nPress Ctrl+C to stop all services...")
    print("=" * 50)
    
    try:
        # Keep the script running
        while True:
            time.sleep(1)
            
            # Check if processes are still running
            if fastapi_process.poll() is not None:
                print("❌ FastAPI backend stopped unexpectedly")
                break
                
            if resume_parser_process.poll() is not None:
                print("❌ Resume parser stopped unexpectedly")
                break
                
    except KeyboardInterrupt:
        print("\n🛑 Stopping services...")
        
        # Terminate processes
        if fastapi_process.poll() is None:
            fastapi_process.terminate()
            print("✅ FastAPI backend stopped")
            
        if resume_parser_process.poll() is None:
            resume_parser_process.terminate()
            print("✅ Resume parser stopped")
            
        print("👋 All services stopped")

if __name__ == "__main__":
    main()
