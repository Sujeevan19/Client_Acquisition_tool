# Quick Start Script for Windows
# Run this file to automatically set up and start the project

@echo off
echo.
echo ===================================================
echo Client Acquisition Tool - Quick Start
echo ===================================================
echo.

echo [1/5] Setting up backend...
cd backend
if not exist "venv" (
    python -m venv venv
    echo Virtual environment created
)

call venv\Scripts\activate.bat
pip install -r requirements.txt -q
echo Backend setup complete!

echo.
echo [2/5] Starting backend server...
start cmd /k "cd backend && venv\Scripts\activate.bat && python main.py"
timeout /t 3 /nobreak

echo.
echo [3/5] Setting up frontend...
cd ../frontend
if not exist "node_modules" (
    call npm install -q
    echo Frontend dependencies installed
)
echo Frontend setup complete!

echo.
echo [4/5] Starting frontend server...
start cmd /k "cd frontend && npm start"

echo.
echo ===================================================
echo Setup Complete!
echo ===================================================
echo.
echo Backend running at:  http://localhost:8000
echo Frontend running at: http://localhost:3000
echo.
echo The browser will open shortly...
echo.
timeout /t 5

start http://localhost:3000
