# Requirements Guide

This document explains the different requirements files and which one to use for your needs.

## Quick Reference

| File | Size | Use Case | Install Command |
|------|------|----------|-----------------|
| `requirements.txt` | ~200MB | **Basic usage, mock mode, minimal features** | `pip install -r requirements.txt` |
| `requirements-full.txt` | ~2GB | **Full RAG features with real LLM** | `pip install -r requirements-full.txt` |
| `requirements-dev.txt` | ~300MB | **Development and testing** | `pip install -r requirements-dev.txt` |
| `requirements-voice.txt` | ~250MB | **Voice I/O features** | `pip install -r requirements-voice.txt` |

## Detailed Breakdown

### requirements.txt (Minimal)

**Size:** ~200MB
**Install Time:** ~2-5 minutes

**Includes:**
- OpenAI client (for LM Studio API)
- Gradio web UI
- Configuration management (dotenv, PyYAML)
- Markdown processing
- Cryptography for continuity tracking
- Basic utilities (requests, numpy)

**Use When:**
- Testing the app in mock mode
- Running without LM Studio
- Minimal disk space available
- Quick setup needed
- Don't need RAG features

**Install:**
```bash
pip install -r requirements.txt
```

**Run:**
```bash
export LM_STUDIO_MOCK_MODE=true
./run.sh
```

---

### requirements-full.txt (Complete)

**Size:** ~2GB (includes PyTorch)
**Install Time:** ~10-20 minutes

**Includes:**
- Everything from `requirements.txt`
- PyTorch (for embeddings and ML)
- FAISS (vector search)
- Sentence-transformers (embeddings)
- LangChain (RAG orchestration)

**Use When:**
- Using real LLM (LM Studio or Ollama)
- Need RAG features with Obsidian vault
- Running in production
- Have sufficient disk space

**Install:**
```bash
pip install -r requirements-full.txt
```

**Run:**
```bash
./run.sh  # With LM Studio running
```

---

### requirements-dev.txt (Development)

**Size:** ~300MB
**Install Time:** ~5-10 minutes

**Includes:**
- Everything from `requirements.txt`
- Testing tools (pytest, coverage)
- Code quality (black, flake8, mypy)
- Development utilities (ipython, ipdb)
- Documentation tools (mkdocs)
- Security scanning (bandit, safety)

**Use When:**
- Contributing to the project
- Writing tests
- Debugging issues
- Building documentation

**Install:**
```bash
pip install -r requirements-dev.txt
```

**Run Tests:**
```bash
pytest tests/ -v
```

---

### requirements-voice.txt (Voice I/O)

**Size:** ~250MB
**Install Time:** ~5-10 minutes

**Includes:**
- Everything from `requirements.txt`
- SpeechRecognition
- pyttsx3 (text-to-speech)
- PyAudio (audio I/O)

**Use When:**
- Need voice input/output features
- Building voice-enabled interfaces
- Accessibility requirements

**Platform Notes:**
- **macOS:** Works out of the box
- **Linux:** Requires system dependencies:
  ```bash
  sudo apt-get install portaudio19-dev python3-pyaudio
  ```
- **Windows:** May need to download PyAudio wheel separately

**Install:**
```bash
pip install -r requirements-voice.txt
```

---

## Recommended Installation Paths

### Path 1: Just Testing (Mock Mode)

```bash
# Minimal install
pip install -r requirements.txt

# Run in mock mode (no LM Studio needed)
export LM_STUDIO_MOCK_MODE=true
./run.sh
```

**Pros:** Fast, lightweight, no external dependencies
**Cons:** Mock responses only, no real LLM

---

### Path 2: Full Production Setup

```bash
# Complete install
pip install -r requirements-full.txt

# Install and start LM Studio separately
# Then run:
./run.sh
```

**Pros:** All features, real LLM, RAG support
**Cons:** Large download, requires LM Studio

---

### Path 3: Development

```bash
# Install development tools
pip install -r requirements-dev.txt

# Optionally install full deps too
pip install -r requirements-full.txt

# Run tests
pytest
```

**Pros:** Full dev tooling, testing, linting
**Cons:** Largest install

---

### Path 4: Custom Combination

You can combine requirements files:

```bash
# Core + dev tools (no heavy ML deps)
pip install -r requirements.txt -r requirements-dev.txt

# Full + voice
pip install -r requirements-full.txt -r requirements-voice.txt
```

---

## Troubleshooting

### PyTorch Installation Fails

**Problem:** PyTorch download is too large or fails

**Solution:** Use minimal install and mock mode:
```bash
pip install -r requirements.txt
export LM_STUDIO_MOCK_MODE=true
```

Or install CPU-only PyTorch:
```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

---

### PyAudio Won't Install

**Problem:** `pyaudio` installation fails with compiler errors

**Solution 1 (Skip voice features):**
```bash
# Just use requirements.txt without voice
pip install -r requirements.txt
```

**Solution 2 (Install system deps):**
```bash
# Linux
sudo apt-get install portaudio19-dev

# macOS
brew install portaudio

# Then retry
pip install -r requirements-voice.txt
```

---

### Out of Disk Space

**Problem:** Not enough space for full install

**Solution:** Use minimal install:
```bash
pip install -r requirements.txt  # Only ~200MB
export LM_STUDIO_MOCK_MODE=true
./run.sh
```

---

### Slow Installation

**Problem:** Installation taking too long

**Solution:** Use pip cache and upgrade pip:
```bash
pip install --upgrade pip
pip install --cache-dir ~/.cache/pip -r requirements-full.txt
```

Or install in parallel (faster):
```bash
pip install -r requirements.txt && \
pip install torch torchvision torchaudio && \
pip install -r requirements-full.txt
```

---

## Version Management

### Using pip-tools

For reproducible builds:

```bash
# Install pip-tools
pip install pip-tools

# Generate locked versions
pip-compile requirements.txt -o requirements.lock
pip-compile requirements-full.txt -o requirements-full.lock

# Install from lock file
pip install -r requirements.lock
```

### Using Poetry

```bash
# Install poetry
curl -sSL https://install.python-poetry.org | python3 -

# Install dependencies
poetry install

# Add new dependency
poetry add some-package
```

---

## Upgrading Dependencies

```bash
# Upgrade all packages
pip install --upgrade -r requirements.txt

# Upgrade specific package
pip install --upgrade gradio

# Check for outdated packages
pip list --outdated
```

---

## FAQ

**Q: Which file should I use?**
A: Start with `requirements.txt` for testing. Use `requirements-full.txt` for production.

**Q: Can I use the app without PyTorch?**
A: Yes! Use `requirements.txt` and enable mock mode.

**Q: Do I need all these dependencies?**
A: No. Core (`requirements.txt`) is enough for basic functionality.

**Q: How do I minimize installation size?**
A: Use `requirements.txt` only. Skip `requirements-full.txt`.

**Q: Can I install voice features later?**
A: Yes! `pip install -r requirements-voice.txt` anytime.

---

**Need Help?**

- Run `./check.sh` to verify your installation
- See `docs/INSTALL_CROSSPLATFORM.md` for platform-specific guides
- Check `docs/DEVELOPMENT.md` for development setup

**Maintained by:** AMOS Dev Twin
**Last Updated:** 2025-11-16
