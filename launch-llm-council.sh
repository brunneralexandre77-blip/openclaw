#!/bin/bash
# LLM Council Launcher

echo "🚀 Starting LLM Council..."
echo "This will open in your browser at http://localhost:8000"
echo ""

cd /Users/milfred/.openclaw/workspace/llm-council

# Check if already running
if lsof -Pi :8000 -sTCP:LISTEN -t >/dev/null 2>&1; then
    echo "✅ LLM Council is already running!"
    echo "Open: http://localhost:8000"
    exit 0
fi

# Start the backend
echo "Starting backend server..."
python3 -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload &

# Wait for server to start
sleep 3

# Open browser
echo "Opening browser..."
open http://localhost:8000

echo ""
echo "✅ LLM Council is running!"
echo "🌐 URL: http://localhost:8000"
echo ""
echo "To stop: Press Ctrl+C in this terminal or run: pkill -f uvicorn"

# Keep terminal open
wait
