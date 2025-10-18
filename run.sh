#!/bin/bash

# Image to Video Generator - Run Script
# This script sets up and runs the Flask application on macOS/Linux

echo ""
echo "========================================"
echo " Image to Video Generator - Starting"
echo "========================================"
echo ""

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
    echo "Virtual environment created."
fi

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt

# Check if .env exists
if [ ! -f ".env" ]; then
    echo ""
    echo "WARNING: .env file not found!"
    echo "Please copy .env.example to .env and add your Google API key"
    echo ""
    exit 1
fi

# Start the application
echo ""
echo "Starting Flask application..."
echo ""
echo "Open your browser at: http://localhost:5000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python app.py
