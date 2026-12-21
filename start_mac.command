#!/bin/bash
# -------------------------------------------------------------
# ScholarPath AI — One-Click macOS Launcher
# Works on MacBook M-Series (Apple Silicon M1/M2/M3/M4) & Intel
# -------------------------------------------------------------

cd "$(dirname "$0")"

echo "=========================================================="
echo "  🎓 Launching ScholarPath AI..."
echo "  Directory: $(pwd)"
echo "=========================================================="

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Error: Python 3 was not found. Please install Python 3 on your Mac."
    exit 1
fi

# Create virtual environment if it does not exist
if [ ! -d ".venv" ]; then
    echo "📦 Setting up local Python virtual environment (.venv)..."
    python3 -m venv .venv
fi

# Activate virtual environment
source .venv/bin/activate

# Install / verify dependencies
echo "🔍 Checking dependencies..."
pip install -q -r requirements.txt

# Start the Flask application
echo "🚀 Starting ScholarPath AI application..."
python3 app.py
