#!/bin/bash

echo "=========================================="
echo "  Mission Control - Quick Start"
echo "=========================================="
echo ""

# Check if pnpm is installed
if ! command -v pnpm &> /dev/null; then
    echo "Installing pnpm..."
    npm install -g pnpm
fi

# Install dependencies
echo "Installing dependencies..."
pnpm install

# Setup database
echo "Setting up database..."
cd backend
pnpm db:migrate
cd ..

# Start both services
echo ""
echo "Starting services..."
echo "Backend will run on http://localhost:3000"
echo "Frontend will run on http://localhost:3001"
echo ""

# Start backend in background
cd backend
pnpm dev &
BACKEND_PID=$!
cd ..

# Wait a moment for backend to start
sleep 2

# Start frontend
cd frontend
pnpm dev

# Cleanup on exit
trap "kill $BACKEND_PID; exit" INT TERM EXIT
