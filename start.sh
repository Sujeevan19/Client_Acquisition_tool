#!/bin/bash
# Quick Start Script for macOS/Linux
# Run this file to automatically set up and start the project

echo ""
echo "==================================================="
echo "Client Acquisition Tool - Quick Start"
echo "==================================================="
echo ""

echo "[1/5] Setting up backend..."
cd backend
if [ ! -d "venv" ]; then
    python3 -m venv venv
    echo "Virtual environment created"
fi

source venv/bin/activate
pip install -r requirements.txt -q
echo "Backend setup complete!"

echo ""
echo "[2/5] Starting backend server..."
python main.py &
BACKEND_PID=$!
sleep 3

echo ""
echo "[3/5] Setting up frontend..."
cd ../frontend
if [ ! -d "node_modules" ]; then
    npm install -q
    echo "Frontend dependencies installed"
fi
echo "Frontend setup complete!"

echo ""
echo "[4/5] Starting frontend server..."
npm start &
FRONTEND_PID=$!

echo ""
echo "==================================================="
echo "Setup Complete!"
echo "==================================================="
echo ""
echo "Backend running at:  http://localhost:8000"
echo "Frontend running at: http://localhost:3000"
echo ""
echo "The browser will open shortly..."
echo ""

sleep 5
open http://localhost:3000 || xdg-open http://localhost:3000 || echo "Please open http://localhost:3000 in your browser"

wait $BACKEND_PID $FRONTEND_PID
