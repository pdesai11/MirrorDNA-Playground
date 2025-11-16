#!/bin/bash
# Installation script for Sovereign Chatbot
# Cross-platform with platform-specific optimizations

set -e
trap 'echo "Installation failed on line $LINENO. Exit code: $?"; exit 1' ERR

# Color codes
RED='\033[0;31m'
YELLOW='\033[1;33m'
GREEN='\033[0;32m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Functions
error() {
    echo -e "${RED}✗ Error: $1${NC}" >&2
    exit 1
}

warn() {
    echo -e "${YELLOW}⚠ Warning: $1${NC}"
}

success() {
    echo -e "${GREEN}✓ $1${NC}"
}

info() {
    echo -e "${BLUE}ℹ $1${NC}"
}

# Detect platform
OS=$(uname -s)
ARCH=$(uname -m)

echo "═══════════════════════════════════════════════════════════"
echo "  Sovereign Chatbot - Installation Script"
echo "  Platform: $OS ($ARCH)"
echo "═══════════════════════════════════════════════════════════"
echo

# Check Python version
echo "Checking Python version..."

if ! command -v python3 &> /dev/null; then
    error "Python 3 not found. Please install Python 3.9 or higher."
fi

PYTHON_VERSION=$(python3 --version 2>&1 | awk '{print $2}')
PYTHON_MAJOR=$(echo $PYTHON_VERSION | cut -d. -f1)
PYTHON_MINOR=$(echo $PYTHON_VERSION | cut -d. -f2)

if [ "$PYTHON_MAJOR" -lt 3 ] || ([ "$PYTHON_MAJOR" -eq 3 ] && [ "$PYTHON_MINOR" -lt 9 ]); then
    error "Python $PYTHON_VERSION found, but 3.9+ required"
fi

success "Python $PYTHON_VERSION detected"

# Check if we're in a virtual environment
if [[ -z "$VIRTUAL_ENV" ]]; then
    echo
    echo "⚠️  Warning: Not in a virtual environment"
    echo "It's recommended to use a virtual environment."
    echo
    read -p "Create a virtual environment? (y/n) " -n 1 -r
    echo
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        echo "Creating virtual environment..."
        python3 -m venv venv
        echo "Activating virtual environment..."
        source venv/bin/activate
    fi
fi

echo
echo "Installing Python dependencies..."
echo "This may take several minutes..."
echo

# Upgrade pip
info "Upgrading pip..."
if ! pip install --upgrade pip; then
    error "Failed to upgrade pip"
fi
success "pip upgraded"

# Platform-specific PyTorch installation
echo
info "Installing PyTorch..."

case "$OS" in
    Darwin)
        if [[ "$ARCH" == "arm64" ]]; then
            info "Detected Apple Silicon - installing PyTorch with Metal support"
            if ! pip install torch torchvision torchaudio; then
                error "Failed to install PyTorch"
            fi
        else
            info "Detected Intel Mac - installing standard PyTorch"
            if ! pip install torch torchvision torchaudio; then
                error "Failed to install PyTorch"
            fi
        fi
        ;;
    Linux)
        info "Installing PyTorch (CPU version for Linux)"
        if ! pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu; then
            warn "Failed to install CPU-specific PyTorch, trying default..."
            if ! pip install torch torchvision torchaudio; then
                error "Failed to install PyTorch"
            fi
        fi
        ;;
    *)
        info "Installing default PyTorch"
        if ! pip install torch torchvision torchaudio; then
            error "Failed to install PyTorch"
        fi
        ;;
esac

success "PyTorch installed"

# Install other requirements
echo
info "Installing other dependencies..."
if ! pip install -r requirements.txt; then
    error "Failed to install requirements"
fi
success "Dependencies installed"

# Verify critical imports
echo
info "Verifying installation..."
FAILED_IMPORTS=0

for package in openai gradio yaml dotenv faiss sentence_transformers langchain; do
    if python3 -c "import $package" 2>/dev/null; then
        success "$package verified"
    else
        error "Failed to import $package"
        FAILED_IMPORTS=1
    fi
done

if [ $FAILED_IMPORTS -eq 1 ]; then
    error "Some packages failed to import. Installation incomplete."
fi

success "All packages verified successfully"

echo
echo "═══════════════════════════════════════════════════════════"
success "Installation Complete!"
echo "═══════════════════════════════════════════════════════════"
echo
echo "Next steps:"
echo
echo "1. (Optional) Install LM Studio for real LLM inference:"
echo "   Download from: https://lmstudio.ai"
echo "   Or use mock mode for testing (no LM Studio needed)"
echo
echo "2. Download Llama 3.1 8B in LM Studio (if using real LLM):"
echo "   - Open LM Studio"
echo "   - Go to the Models tab"
echo "   - Search for 'llama-3.1-8b' or 'llama-3.1-8b-instruct'"
echo "   - Download Q4 or Q5 quantization (recommended)"
echo
echo "3. Start LM Studio local server (if using real LLM):"
echo "   - In LM Studio, go to the 'Local Server' tab"
echo "   - Load the Llama 3.1 8B model"
echo "   - Click 'Start Server' (default port: 1234)"
echo
echo "4. (Optional) Set up Obsidian vault for RAG:"
echo "   export OBSIDIAN_VAULT_PATH=/path/to/your/vault"
echo "   Or use the default ./obsidian_vault"
echo
echo "5. Verify your installation:"
echo "   ./check.sh"
echo
echo "6. Run the chatbot:"
echo "   ./run.sh                    # Web UI mode (recommended)"
echo "   ./run.sh --cli              # CLI mode"
echo "   python main.py              # Direct Python execution"
echo
echo "7. To test without LM Studio (mock mode):"
echo "   export LM_STUDIO_MOCK_MODE=true"
echo "   ./run.sh"
echo
echo "═══════════════════════════════════════════════════════════"
echo

# Create example vault directory if it doesn't exist
if [ ! -d "obsidian_vault" ]; then
    echo "Creating example vault directory..."
    mkdir -p obsidian_vault
    cat > obsidian_vault/welcome.md << 'EOF'
---
title: Welcome to MirrorDNA
tags: [mirrordna, introduction]
---

# Welcome to MirrorDNA Sovereign Chatbot

This is your Obsidian vault for the MirrorDNA chatbot.

## What is this?

The Sovereign Chatbot uses this vault as its knowledge base through RAG (Retrieval-Augmented Generation). Any markdown files you place here will be indexed and used to enhance the chatbot's responses.

## How it works

1. **Semantic Search**: The chatbot uses FAISS + sentence-transformers to find relevant information
2. **Source Citations**: Responses include citations to the source documents
3. **Anti-Hallucination**: Facts are verified against vault contents
4. **Continuity**: Conversation history is tracked with cryptographic checksums

## Adding Your Own Content

Simply add markdown files to this directory. The chatbot will automatically index them.

Example topics:
- Personal notes
- Research documents
- Code documentation
- Meeting notes
- Project specs

The more content you add, the smarter your sovereign assistant becomes.

## MirrorDNA Protocol

This chatbot implements the MirrorDNA protocol with:
- **Tri-Twin Architecture**: Human, Reflection, Execution anchors
- **Glyph System**: Symbolic continuity tracking
- **Master Citation v15.2**: Protocol compliance

◈ The nexus awaits.
EOF

    echo "✓ Created example vault at ./obsidian_vault"
fi

echo "Installation script complete!"
echo
