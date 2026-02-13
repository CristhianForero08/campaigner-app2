#!/usr/bin/env python3
"""
Force reload the server by stopping and restarting uvicorn
"""
import subprocess
import time
import sys

print("Stopping any running uvicorn processes...")
try:
    # Kill uvicorn processes on Windows
    subprocess.run(["taskkill", "/F", "/IM", "python.exe", "/FI", "WINDOWTITLE eq*uvicorn*"], 
                   capture_output=True, shell=True)
except Exception as e:
    print(f"Warning: {e}")

print("Waiting 2 seconds...")
time.sleep(2)

print("Starting uvicorn server...")
subprocess.Popen(["uvicorn", "campaigner_core.main:app", "--reload"], 
                 cwd=r"c:\Users\crist\OneDrive\Escritorio\Campaigner")

print("Server restarted! Check http://localhost:8000")
