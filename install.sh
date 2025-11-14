#!/bin/bash
# Installation script for Sovereign Chatbot
# Mac Mini M4 optimized

set -e

echo "═══════════════════════════════════════════════════════════"
echo "  Sovereign Chatbot - Installation Script"
echo "  Mac Mini M4 / 24GB RAM"
echo "═══════════════════════════════════════════════════════════"
echo

# Check Python version
echo "Checking Python version..."
python3 --version

if ! command -v python3 &> /dev/null; then
    echo "Error: Python 3 not found. Please install Python 3.9 or higher."
    exit 1
fi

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
pip install --upgrade pip

# Install PyTorch (Mac M4 optimized)
echo "Installing PyTorch (Metal acceleration for M4)..."
pip install torch torchvision torchaudio

# Install requirements
echo "Installing other dependencies..."
pip install -r requirements.txt

echo
echo "═══════════════════════════════════════════════════════════"
echo "  Installation Complete!"
echo "═══════════════════════════════════════════════════════════"
echo
echo "Next steps:"
echo
echo "1. Install LM Studio:"
echo "   Download from: https://lmstudio.ai"
echo "   Install and launch LM Studio"
echo
echo "2. Download Llama 3.1 8B in LM Studio:"
echo "   - Open LM Studio"
echo "   - Go to the Models tab"
echo "   - Search for 'llama-3.1-8b'"
echo "   - Download the model"
echo
echo "3. Start LM Studio local server:"
echo "   - In LM Studio, go to the 'Local Server' tab"
echo "   - Load the Llama 3.1 8B model"
echo "   - Click 'Start Server' (default port: 1234)"
echo
echo "4. (Optional) Set up Obsidian vault:"
echo "   export OBSIDIAN_VAULT_PATH=/path/to/your/vault"
echo
echo "5. Run the chatbot:"
echo "   python main.py              # Web UI mode"
echo "   python main.py --cli        # CLI mode"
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
