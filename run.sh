#!/bin/bash
# Run script for Sovereign Chatbot

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Check if LM Studio is running
echo "Checking LM Studio connection..."
if ! curl -s http://localhost:1234/v1/models > /dev/null 2>&1; then
    echo "⚠️  Warning: Cannot connect to LM Studio at http://localhost:1234"
    echo ""
    echo "Please ensure:"
    echo "  1. LM Studio is installed and running"
    echo "  2. Llama 3.1 8B model is loaded"
    echo "  3. Local server is started on port 1234"
    echo ""
    read -p "Continue anyway? (y/n) " -n 1 -r
    echo
    if [[ ! $REPLY =~ ^[Yy]$ ]]; then
        exit 1
    fi
fi

# Run the chatbot
echo "Starting Sovereign Chatbot..."
python main.py "$@"
