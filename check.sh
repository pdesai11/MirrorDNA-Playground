#!/bin/bash
# Pre-flight check script for MirrorDNA Playground
# Validates environment before running the application

set +e  # Don't exit on errors - we want to report all issues

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║   MirrorDNA Playground - Pre-flight Environment Check    ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo

ERRORS=0
WARNINGS=0

# Color codes
RED='\033[0;31m'
YELLOW='\033[1;33m'
GREEN='\033[0;32m'
NC='\033[0m' # No Color

# Check functions
check_pass() {
    echo -e "${GREEN}✓${NC} $1"
}

check_fail() {
    echo -e "${RED}✗${NC} $1"
    ((ERRORS++))
}

check_warn() {
    echo -e "${YELLOW}⚠${NC} $1"
    ((WARNINGS++))
}

# 1. Check Python version
echo "Checking Python environment..."
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1 | cut -d' ' -f2)
    PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
    PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

    if [ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -ge 9 ]; then
        check_pass "Python $PYTHON_VERSION (>= 3.9 required)"
    else
        check_fail "Python $PYTHON_VERSION found, but 3.9+ required"
    fi
else
    check_fail "Python 3 not found"
fi

# 2. Check virtual environment
if [[ -n "$VIRTUAL_ENV" ]]; then
    check_pass "Virtual environment active: $VIRTUAL_ENV"
elif [ -d "venv" ]; then
    check_warn "Virtual environment exists but not activated (run: source venv/bin/activate)"
else
    check_warn "No virtual environment found (recommended to create one)"
fi

# 3. Check required Python packages
echo
echo "Checking Python dependencies..."

REQUIRED_PACKAGES=(
    "openai"
    "gradio"
    "faiss"
    "sentence_transformers"
    "langchain"
    "frontmatter"
    "yaml"
    "dotenv"
)

for package in "${REQUIRED_PACKAGES[@]}"; do
    if python3 -c "import $package" 2>/dev/null; then
        check_pass "$package installed"
    else
        check_fail "$package not installed (run: ./install.sh or pip install -r requirements.txt)"
    fi
done

# 4. Check optional dependencies
echo
echo "Checking optional dependencies..."

if python3 -c "import speech_recognition" 2>/dev/null; then
    check_pass "speech_recognition installed (voice I/O available)"
else
    check_warn "speech_recognition not installed (voice I/O unavailable)"
fi

if python3 -c "import pyttsx3" 2>/dev/null; then
    check_pass "pyttsx3 installed (TTS available)"
else
    check_warn "pyttsx3 not installed (TTS unavailable)"
fi

# 5. Check LM Studio connection
echo
echo "Checking LM Studio..."

if command -v curl &> /dev/null; then
    if curl -s --connect-timeout 3 http://localhost:1234/v1/models > /dev/null 2>&1; then
        check_pass "LM Studio is running and accessible at http://localhost:1234"

        # Try to get model info
        MODELS=$(curl -s http://localhost:1234/v1/models 2>/dev/null | python3 -c "import sys, json; data=json.load(sys.stdin); print(len(data.get('data', [])))" 2>/dev/null || echo "0")
        if [ "$MODELS" -gt 0 ]; then
            check_pass "LM Studio has $MODELS model(s) loaded"
        else
            check_warn "LM Studio is running but no models loaded"
        fi
    else
        check_warn "Cannot connect to LM Studio at http://localhost:1234 (app will run in mock mode if available)"
    fi
else
    check_warn "curl not installed, cannot check LM Studio connection"
fi

# 6. Check configuration files
echo
echo "Checking configuration files..."

if [ -f "config.yaml" ]; then
    check_pass "config.yaml found"
else
    check_fail "config.yaml not found"
fi

if [ -f ".env" ]; then
    check_pass ".env found"
elif [ -f ".env.example" ]; then
    check_warn ".env not found (using defaults from .env.example)"
else
    check_warn "Neither .env nor .env.example found"
fi

# 7. Check Obsidian vault
echo
echo "Checking Obsidian vault..."

VAULT_PATH="${OBSIDIAN_VAULT_PATH:-./obsidian_vault}"

if [ -d "$VAULT_PATH" ]; then
    MD_FILES=$(find "$VAULT_PATH" -name "*.md" 2>/dev/null | wc -l)
    if [ "$MD_FILES" -gt 0 ]; then
        check_pass "Obsidian vault found at $VAULT_PATH ($MD_FILES markdown files)"
    else
        check_warn "Obsidian vault directory exists but contains no markdown files"
    fi
else
    check_warn "Obsidian vault not found at $VAULT_PATH (RAG features will be disabled)"
fi

# 8. Check directories and permissions
echo
echo "Checking directories..."

if [ -w "." ]; then
    check_pass "Write permission in current directory"
else
    check_fail "No write permission in current directory"
fi

# Create logs directory if it doesn't exist
if [ ! -d "logs" ]; then
    mkdir -p logs/conversations logs/continuity 2>/dev/null && check_pass "Created logs directory" || check_warn "Could not create logs directory"
else
    check_pass "logs directory exists"
fi

# 9. Platform check
echo
echo "Checking platform..."

OS=$(uname -s)
ARCH=$(uname -m)

case "$OS" in
    Darwin)
        check_pass "Running on macOS ($ARCH)"
        if [[ "$ARCH" == "arm64" ]]; then
            check_pass "Apple Silicon detected (optimized for M-series chips)"
        fi
        ;;
    Linux)
        check_pass "Running on Linux ($ARCH)"
        ;;
    MINGW*|MSYS*|CYGWIN*)
        check_warn "Running on Windows ($ARCH) - some features may not work"
        ;;
    *)
        check_warn "Unknown platform: $OS ($ARCH)"
        ;;
esac

# Summary
echo
echo "═══════════════════════════════════════════════════════════"
echo "Summary:"
echo "  Errors:   $ERRORS"
echo "  Warnings: $WARNINGS"
echo "═══════════════════════════════════════════════════════════"
echo

if [ $ERRORS -eq 0 ]; then
    echo -e "${GREEN}✓ Pre-flight check passed!${NC}"
    echo
    echo "Ready to run:"
    echo "  ./run.sh          # Start web UI"
    echo "  ./run.sh --cli    # Start CLI mode"
    echo
    exit 0
else
    echo -e "${RED}✗ Pre-flight check failed with $ERRORS error(s)${NC}"
    echo
    echo "Fix the errors above and run this check again."
    echo
    exit 1
fi
