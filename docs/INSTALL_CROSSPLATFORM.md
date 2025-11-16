# Cross-Platform Installation Guide

This guide provides platform-specific installation instructions for the MirrorDNA Playground on macOS, Linux, and Windows.

## Table of Contents

- [macOS](#macos)
  - [Apple Silicon (M1/M2/M3/M4)](#apple-silicon-m1m2m3m4)
  - [Intel Macs](#intel-macs)
- [Linux](#linux)
  - [Ubuntu/Debian](#ubuntudebian)
  - [Fedora/RHEL/CentOS](#fedorarhel centos)
  - [Arch Linux](#arch-linux)
- [Windows](#windows)
  - [Using WSL2 (Recommended)](#using-wsl2-recommended)
  - [Native Windows](#native-windows)
- [Docker (All Platforms)](#docker-all-platforms)
- [Verification](#verification)

---

## macOS

### Apple Silicon (M1/M2/M3/M4)

**Optimized for Apple Silicon with Metal acceleration**

#### Prerequisites

```bash
# Check macOS version (Ventura 13+ recommended)
sw_vers

# Install Homebrew if not already installed
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3.9+
brew install python@3.11

# Verify Python
python3 --version  # Should be 3.9+
```

#### Installation

```bash
# 1. Clone repository
git clone https://github.com/MirrorDNA-Reflection-Protocol/MirrorDNA-Playground.git
cd MirrorDNA-Playground

# 2. Create virtual environment
python3 -m venv venv

# 3. Activate virtual environment
source venv/bin/activate

# 4. Upgrade pip
pip install --upgrade pip

# 5. Install PyTorch with Metal support
pip install torch torchvision torchaudio

# 6. Install other dependencies
pip install -r requirements.txt

# 7. Verify installation
./check.sh
```

#### Install LM Studio

```bash
# Download LM Studio for macOS (Apple Silicon)
open https://lmstudio.ai/download

# After installation:
# 1. Open LM Studio
# 2. Go to "Models" tab
# 3. Search for "llama-3.1-8b" or "llama-3.1-8b-instruct"
# 4. Download GGUF Q4 or Q5 quantization (smaller, faster on M-series)
# 5. Go to "Local Server" tab
# 6. Load the model
# 7. Click "Start Server" (port 1234)
```

---

### Intel Macs

**Compatible with Intel-based Macs**

#### Prerequisites

```bash
# Install Homebrew
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3.9+
brew install python@3.11
```

#### Installation

```bash
# 1. Clone repository
git clone https://github.com/MirrorDNA-Reflection-Protocol/MirrorDNA-Playground.git
cd MirrorDNA-Playground

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# 4. Verify
./check.sh
```

**Note:** LM Studio installation is the same as Apple Silicon above.

---

## Linux

### Ubuntu/Debian

**Tested on Ubuntu 20.04+, Debian 11+**

#### Prerequisites

```bash
# Update package list
sudo apt update

# Install Python and development tools
sudo apt install -y python3 python3-pip python3-venv python3-dev \
  build-essential git curl wget

# Verify Python version
python3 --version  # Should be 3.9+
```

#### Installation

```bash
# 1. Clone repository
git clone https://github.com/MirrorDNA-Reflection-Protocol/MirrorDNA-Playground.git
cd MirrorDNA-Playground

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 3. Upgrade pip
pip install --upgrade pip

# 4. Install dependencies
pip install -r requirements.txt

# 5. Verify
chmod +x check.sh
./check.sh
```

#### Install LM Studio (Linux)

```bash
# Download LM Studio AppImage
wget https://lmstudio.ai/download/linux

# Make executable
chmod +x lmstudio-*.AppImage

# Run LM Studio
./lmstudio-*.AppImage

# Follow same model download steps as macOS
```

**Alternative:** Use Ollama for Linux (lighter weight):
```bash
# Install Ollama
curl -fsSL https://ollama.com/install.sh | sh

# Pull Llama 3.1
ollama pull llama3.1:8b

# Run Ollama server (compatible with OpenAI API)
ollama serve
```

---

### Fedora/RHEL/CentOS

#### Prerequisites

```bash
# Install Python and development tools
sudo dnf install -y python3 python3-pip python3-devel \
  gcc gcc-c++ make git curl wget

# Verify Python version
python3 --version
```

#### Installation

Follow the same installation steps as Ubuntu/Debian above.

---

### Arch Linux

#### Prerequisites

```bash
# Install Python and development tools
sudo pacman -S python python-pip base-devel git curl wget

# Verify Python version
python --version
```

#### Installation

```bash
# Follow the same steps as Ubuntu/Debian, but use:
python -m venv venv  # Instead of python3
source venv/bin/activate
pip install -r requirements.txt
./check.sh
```

---

## Windows

### Using WSL2 (Recommended)

**Best experience on Windows - runs Linux environment**

#### Prerequisites

```powershell
# 1. Enable WSL2
wsl --install

# 2. Install Ubuntu from Microsoft Store
# Search for "Ubuntu 22.04 LTS" in Microsoft Store

# 3. Launch Ubuntu and create user account
```

#### Installation (Inside WSL2 Ubuntu)

```bash
# Update packages
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install -y python3 python3-pip python3-venv python3-dev \
  build-essential git curl wget

# Clone repository
git clone https://github.com/MirrorDNA-Reflection-Protocol/MirrorDNA-Playground.git
cd MirrorDNA-Playground

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt

# Verify
chmod +x check.sh
./check.sh
```

#### Install LM Studio (Windows)

```powershell
# Download from browser:
# https://lmstudio.ai/download

# Install and run LM Studio on Windows
# It will be accessible from WSL2 at localhost:1234
```

---

### Native Windows

**Less tested - WSL2 recommended**

#### Prerequisites

1. Install Python 3.9+ from [python.org](https://www.python.org/downloads/)
   - Check "Add Python to PATH" during installation
2. Install Git from [git-scm.com](https://git-scm.com/download/win)
3. Install Visual C++ Build Tools:
   ```powershell
   # Download from:
   https://visualstudio.microsoft.com/visual-cpp-build-tools/
   ```

#### Installation (PowerShell)

```powershell
# 1. Clone repository
git clone https://github.com/MirrorDNA-Reflection-Protocol/MirrorDNA-Playground.git
cd MirrorDNA-Playground

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
.\venv\Scripts\Activate.ps1

# If you get execution policy error:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# 4. Upgrade pip
python -m pip install --upgrade pip

# 5. Install dependencies
pip install -r requirements.txt

# 6. Run manually (check.sh won't work on Windows)
python main.py
```

**Note:** Some features (shell scripts) may not work on native Windows. WSL2 is strongly recommended.

---

## Docker (All Platforms)

**Platform-agnostic containerized deployment**

### Prerequisites

- Docker Desktop installed ([download](https://www.docker.com/products/docker-desktop/))
- 8GB+ RAM allocated to Docker

### Dockerfile

Create a `Dockerfile` in the repository root:

```dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Create necessary directories
RUN mkdir -p logs/conversations logs/continuity

# Expose port
EXPOSE 7860

# Run application
CMD ["python", "main.py"]
```

### Docker Compose

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  mirrordna-playground:
    build: .
    ports:
      - "7860:7860"
    environment:
      - LM_STUDIO_URL=http://host.docker.internal:1234/v1
      - LM_STUDIO_MOCK_MODE=true  # Set to false if using LM Studio
      - OBSIDIAN_VAULT_PATH=/app/obsidian_vault
      - UI_HOST=0.0.0.0
      - UI_PORT=7860
    volumes:
      - ./obsidian_vault:/app/obsidian_vault
      - ./logs:/app/logs
    restart: unless-stopped
```

### Running with Docker

```bash
# Build and run
docker-compose up -d

# View logs
docker-compose logs -f

# Stop
docker-compose down

# Access at http://localhost:7860
```

---

## Verification

After installation on any platform, verify your setup:

```bash
# Run pre-flight check
./check.sh  # Linux/macOS/WSL2

# Or manually test
python main.py --help

# Test mock mode (no LM Studio required)
export LM_STUDIO_MOCK_MODE=true  # Linux/macOS
# or
$env:LM_STUDIO_MOCK_MODE="true"  # PowerShell

python main.py
```

### Expected Output

```
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              ◈ SOVEREIGN CHATBOT ◈                       ║
║                                                           ║
║         Offline AI Assistant with MirrorDNA              ║
║         Protocol: Master Citation v15.2                  ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

🔧 Mock mode enabled - using mock LLM client
Running on local URL:  http://127.0.0.1:7860
```

---

## Troubleshooting

### Python Version Issues

```bash
# If python3 --version shows < 3.9, install newer version

# macOS
brew install python@3.11

# Ubuntu/Debian
sudo apt install python3.11 python3.11-venv

# Use specific version
python3.11 -m venv venv
```

### Permission Errors (Linux/macOS)

```bash
# Make scripts executable
chmod +x *.sh

# Fix ownership if needed
sudo chown -R $USER:$USER .
```

### Virtual Environment Not Activating (Windows)

```powershell
# Enable scripts in PowerShell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Activate
.\venv\Scripts\Activate.ps1
```

### LM Studio Connection Failed

```bash
# Test connection
curl http://localhost:1234/v1/models

# If fails, check:
# 1. LM Studio is running
# 2. Server is started in LM Studio (port 1234)
# 3. Model is loaded

# Or use mock mode
export LM_STUDIO_MOCK_MODE=true
```

### Missing Build Tools (Windows)

Download and install Visual C++ Build Tools:
https://visualstudio.microsoft.com/visual-cpp-build-tools/

---

## Platform-Specific Notes

### macOS

- **Apple Silicon users:** PyTorch with Metal acceleration is automatically installed
- **Memory:** 8GB minimum, 16GB+ recommended for RAG features
- **Performance:** Expect 10-15 tokens/sec with Q4 quantization on M4

### Linux

- **GPU:** Not required, CPU-only inference works fine
- **systemd:** Can create a service for auto-start (see docs/DEPLOYMENT.md)
- **Firewall:** Open port 7860 if accessing from other machines

### Windows

- **WSL2:** Strongly recommended over native Windows
- **Antivirus:** May need to exclude venv folder from scanning
- **Path length:** Enable long path support if encountering errors

---

## Next Steps

After successful installation:

1. **Configure:** Copy `.env.example` to `.env` and customize
2. **Obsidian Vault:** Add your own markdown files to `obsidian_vault/`
3. **Run:** Execute `./run.sh` (or `python main.py`)
4. **Test:** Visit http://localhost:7860 in your browser
5. **Read:** Check out `docs/USAGE.md` for features

---

**Need Help?**

- Setup issues: See this guide
- Usage questions: See [docs/USAGE.md](USAGE.md)
- Development: See [docs/DEVELOPMENT.md](DEVELOPMENT.md)
- Technical details: See [docs/ARCHITECTURE.md](ARCHITECTURE.md)

**Maintained by:** AMOS Dev Twin
**Last Updated:** 2025-11-16
