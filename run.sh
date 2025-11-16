#!/bin/bash
# Run script for Sovereign Chatbot
# Enhanced with better error handling and validation

set -e  # Exit on error (but we'll handle specific errors)
trap 'echo "Error on line $LINENO. Exit code: $?"' ERR

# Color codes
RED='\033[0;31m'
YELLOW='\033[1;33m'
GREEN='\033[0;32m'
NC='\033[0m' # No Color

# Functions
error() {
    echo -e "${RED}✗ Error: $1${NC}" >&2
}

warn() {
    echo -e "${YELLOW}⚠ Warning: $1${NC}"
}

success() {
    echo -e "${GREEN}✓ $1${NC}"
}

# 1. Check Python version
echo "Checking Python..."
if ! command -v python3 &> /dev/null; then
    error "Python 3 not found. Please install Python 3.9 or higher."
    exit 1
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 9 ]); then
    error "Python $PYTHON_VERSION found, but 3.9+ required"
    exit 1
fi

success "Python $PYTHON_VERSION"

# 2. Activate virtual environment if it exists
if [ -d "venv" ]; then
    echo "Activating virtual environment..."
    source venv/bin/activate
    success "Virtual environment activated"
elif [ -d ".venv" ]; then
    echo "Activating virtual environment..."
    source .venv/bin/activate
    success "Virtual environment activated"
else
    warn "No virtual environment found. Using system Python."
    warn "It's recommended to use a virtual environment (run: python3 -m venv venv)"
fi

# 3. Check if required packages are installed
echo "Checking required packages..."
MISSING_PACKAGES=0

for package in openai gradio yaml dotenv; do
    if ! python3 -c "import $package" 2>/dev/null; then
        error "Package '$package' not installed"
        MISSING_PACKAGES=1
    fi
done

if [ $MISSING_PACKAGES -eq 1 ]; then
    echo ""
    error "Required packages missing. Run: ./install.sh or pip install -r requirements.txt"
    exit 1
fi

success "All required packages installed"

# 4. Check if LM Studio is running (with timeout)
echo "Checking LM Studio connection..."
LM_STUDIO_AVAILABLE=0

if command -v curl &> /dev/null; then
    if curl -s --connect-timeout 2 --max-time 5 http://localhost:1234/v1/models > /dev/null 2>&1; then
        success "LM Studio is running at http://localhost:1234"
        LM_STUDIO_AVAILABLE=1
    else
        warn "Cannot connect to LM Studio at http://localhost:1234"
    fi
else
    warn "curl not available, skipping LM Studio check"
fi

# 5. Handle LM Studio unavailability
if [ $LM_STUDIO_AVAILABLE -eq 0 ]; then
    echo ""
    echo "LM Studio is not accessible. Options:"
    echo ""
    echo "  [1] Continue in MOCK MODE (no real LLM, for testing)"
    echo "  [2] Exit and start LM Studio first"
    echo ""
    read -p "Choose option (1 or 2): " -n 1 -r
    echo

    if [[ $REPLY == "1" ]]; then
        export LM_STUDIO_MOCK_MODE=true
        warn "Running in MOCK MODE - responses will be simulated"
    elif [[ $REPLY == "2" ]]; then
        echo ""
        echo "To start LM Studio:"
        echo "  1. Open LM Studio application"
        echo "  2. Go to 'Local Server' tab"
        echo "  3. Load Llama 3.1 8B model"
        echo "  4. Click 'Start Server' (port 1234)"
        echo ""
        echo "Then run this script again."
        exit 0
    else
        error "Invalid option. Exiting."
        exit 1
    fi
fi

# 6. Check if config.yaml exists
if [ ! -f "config.yaml" ]; then
    error "config.yaml not found. Please ensure it exists."
    exit 1
fi

# 7. Check if logs directory exists, create if not
if [ ! -d "logs" ]; then
    echo "Creating logs directory..."
    mkdir -p logs/conversations logs/continuity
    success "Logs directory created"
fi

# 8. Run the chatbot
echo ""
echo "Starting Sovereign Chatbot..."
echo "═══════════════════════════════════════════════════════════"
echo ""

# Use python3 explicitly
if ! python3 main.py "$@"; then
    echo ""
    error "Application exited with an error"
    echo ""
    echo "Troubleshooting tips:"
    echo "  1. Run ./check.sh to diagnose issues"
    echo "  2. Check logs in ./logs/ directory"
    echo "  3. Ensure all dependencies are installed"
    echo "  4. Try running in mock mode: LM_STUDIO_MOCK_MODE=true ./run.sh"
    exit 1
fi
