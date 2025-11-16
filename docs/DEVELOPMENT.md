# Development Guide

Welcome to the MirrorDNA Playground development guide! This document will help you contribute, debug, and extend the codebase.

## Table of Contents

- [Getting Started](#getting-started)
- [Project Architecture](#project-architecture)
- [Development Workflow](#development-workflow)
- [Debugging](#debugging)
- [Testing](#testing)
- [Code Style](#code-style)
- [Adding Features](#adding-features)
- [Common Tasks](#common-tasks)
- [Troubleshooting](#troubleshooting)

---

## Getting Started

### Prerequisites

- Python 3.9+
- Git
- Text editor or IDE (VS Code, PyCharm, etc.)
- Basic understanding of Python, async programming, and LLMs

### Quick Setup

```bash
# 1. Clone repository
git clone https://github.com/MirrorDNA-Reflection-Protocol/MirrorDNA-Playground.git
cd MirrorDNA-Playground

# 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt  # Development tools

# 4. Verify installation
./check.sh

# 5. Run in mock mode (no LM Studio needed)
export LM_STUDIO_MOCK_MODE=true
./run.sh
```

---

## Project Architecture

### High-Level Overview

```
┌─────────────┐
│  main.py    │  Entry point
└──────┬──────┘
       │
┌──────▼────────────────────────┐
│  src/ui/gradio_app.py         │  Web UI (Gradio)
│  src/chatbot/sovereign_bot.py │  CLI interface
└──────┬────────────────────────┘
       │
┌──────▼────────────────────────┐
│  src/chatbot/sovereign_bot.py │  Main orchestrator
└──┬───┬───┬───┬────────────────┘
   │   │   │   │
   ▼   ▼   ▼   ▼
┌──────────────────────────────────────────────┐
│ LLM  │ RAG  │ Glyph │ Continuity │ Plugins  │
└──────────────────────────────────────────────┘
```

### Directory Structure

```
MirrorDNA-Playground/
├── main.py                 # Entry point
├── config.yaml             # Main configuration
├── .env.example            # Environment template
│
├── src/
│   ├── core/               # Core infrastructure
│   │   ├── llm_client.py        # LM Studio client
│   │   └── mock_llm_client.py   # Mock LLM for testing
│   │
│   ├── rag/                # Retrieval-Augmented Generation
│   │   └── obsidian_rag.py      # Obsidian vault indexing
│   │
│   ├── mirrordna/          # MirrorDNA protocol
│   │   ├── tri_twin.py          # Tri-Twin architecture
│   │   ├── glyph_engine.py      # Glyph mutation system
│   │   └── continuity.py        # Continuity tracking
│   │
│   ├── plugins/            # Optional plugins
│   │   ├── voice_io.py          # Speech recognition + TTS
│   │   ├── artifacts.py         # Code extraction
│   │   └── anti_hallucination.py # Fact verification
│   │
│   ├── chatbot/            # Main orchestrator
│   │   └── sovereign_bot.py     # Chatbot class
│   │
│   └── ui/                 # User interfaces
│       └── gradio_app.py        # Gradio web UI
│
├── tests/                  # Test suite
│   ├── conftest.py              # Pytest fixtures
│   └── test_smoke.py            # Smoke tests
│
├── docs/                   # Documentation
│   ├── ARCHITECTURE.md
│   ├── SETUP.md
│   ├── USAGE.md
│   ├── INSTALL_CROSSPLATFORM.md
│   ├── CONFIGURATION.md
│   └── DEVELOPMENT.md (this file)
│
└── scripts/                # Utility scripts
    ├── install.sh
    ├── run.sh
    └── check.sh
```

### Key Modules

#### `src/core/llm_client.py`
- Interfaces with LM Studio API
- Handles chat completions and token counting
- Automatically falls back to mock mode if LM Studio unavailable

#### `src/chatbot/sovereign_bot.py`
- Main orchestrator that ties everything together
- Processes user messages through the full pipeline
- Manages conversation state and history

#### `src/mirrordna/glyph_engine.py`
- Assigns glyphs to messages based on semantic content
- Tracks glyph trail for symbolic continuity
- Implements the 12-glyph vocabulary

#### `src/rag/obsidian_rag.py`
- Indexes markdown files from Obsidian vault
- Performs semantic search with FAISS
- Returns top-k relevant sources for context

---

## Development Workflow

### Recommended Workflow

1. **Create a feature branch**
   ```bash
   git checkout -b feature/my-new-feature
   ```

2. **Enable mock mode** (faster iteration)
   ```bash
   export LM_STUDIO_MOCK_MODE=true
   ```

3. **Make changes and test**
   ```bash
   # Run tests
   pytest tests/ -v

   # Manual testing
   python main.py
   ```

4. **Run pre-flight check**
   ```bash
   ./check.sh
   ```

5. **Commit and push**
   ```bash
   git add .
   git commit -m "Add new feature"
   git push origin feature/my-new-feature
   ```

6. **Create pull request**

### Hot Reload Development

For rapid iteration on the web UI:

```python
# In main.py or gradio_app.py, enable auto-reload
import gradio as gr

# Add this parameter
interface.launch(
    server_port=7860,
    server_name="127.0.0.1",
    show_error=True,
    debug=True  # Enable debug mode
)
```

### Mock Mode for Faster Development

When developing features that don't require real LLM:

```bash
# Set environment variable
export LM_STUDIO_MOCK_MODE=true

# Or in .env
LM_STUDIO_MOCK_MODE=true

# Run app
./run.sh
```

Mock mode provides:
- Instant responses (no LLM delay)
- Predictable output for testing
- No LM Studio dependency

---

## Debugging

### VS Code Setup

Create `.vscode/launch.json`:

```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "MirrorDNA Playground",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/main.py",
      "console": "integratedTerminal",
      "env": {
        "LM_STUDIO_MOCK_MODE": "true",
        "LOG_LEVEL": "DEBUG"
      },
      "args": []
    },
    {
      "name": "MirrorDNA CLI",
      "type": "python",
      "request": "launch",
      "program": "${workspaceFolder}/main.py",
      "console": "integratedTerminal",
      "env": {
        "LM_STUDIO_MOCK_MODE": "true"
      },
      "args": ["--cli"]
    },
    {
      "name": "Pytest",
      "type": "python",
      "request": "launch",
      "module": "pytest",
      "args": ["tests/", "-v"]
    }
  ]
}
```

**Usage:**
1. Open project in VS Code
2. Press F5 or go to Run > Start Debugging
3. Set breakpoints in code
4. Step through execution

### PyCharm Setup

1. Open project in PyCharm
2. Go to Run > Edit Configurations
3. Add new Python configuration:
   - Script path: `/path/to/main.py`
   - Environment variables: `LM_STUDIO_MOCK_MODE=true;LOG_LEVEL=DEBUG`
   - Working directory: Project root

### Debugging Tips

#### Enable Debug Logging

```bash
export LOG_LEVEL=DEBUG
./run.sh
```

Or in code:

```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

#### Print Debugging

```python
# Use structured logging
import logging
logger = logging.getLogger(__name__)

logger.debug(f"User message: {user_message}")
logger.info(f"Generated response: {response}")
logger.warning(f"Vault not found: {vault_path}")
logger.error(f"LLM call failed: {error}")
```

#### Interactive Debugging

```python
# Insert breakpoint
import pdb; pdb.set_trace()

# Or with ipdb (better interface)
import ipdb; ipdb.set_trace()
```

#### Common Debug Scenarios

**LLM not responding:**
```bash
# Check connection
curl http://localhost:1234/v1/models

# Enable mock mode
export LM_STUDIO_MOCK_MODE=true

# Check logs
tail -f logs/app.log
```

**RAG not finding sources:**
```python
# In src/rag/obsidian_rag.py
logger.debug(f"Indexed {len(chunks)} chunks from {len(documents)} documents")
logger.debug(f"Query: {query}")
logger.debug(f"Top results: {results}")
```

**Glyph engine errors:**
```python
# In src/mirrordna/glyph_engine.py
logger.debug(f"Message analysis: {message}")
logger.debug(f"Selected glyph: {glyph}")
```

---

## Testing

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run specific test file
pytest tests/test_smoke.py

# Run specific test
pytest tests/test_smoke.py::TestMockLLMClient::test_mock_client_response

# Run with coverage
pytest --cov=src --cov-report=html

# Run only smoke tests
pytest -m smoke
```

### Writing Tests

Create new test file in `tests/`:

```python
# tests/test_my_feature.py
import pytest
from src.my_module import my_function

class TestMyFeature:
    """Test my new feature."""

    def test_basic_functionality(self):
        """Test basic use case."""
        result = my_function("input")
        assert result == "expected output"

    def test_edge_case(self):
        """Test edge case."""
        with pytest.raises(ValueError):
            my_function(None)

    def test_with_fixture(self, mock_llm_mode):
        """Test using fixture from conftest.py."""
        # Test runs in mock mode
        from src.core.llm_client import get_llm_client
        client = get_llm_client()
        assert client is not None
```

### Test Fixtures

Add fixtures to `tests/conftest.py`:

```python
@pytest.fixture
def mock_vault(tmp_path):
    """Create temporary test vault."""
    vault = tmp_path / "vault"
    vault.mkdir()

    (vault / "test.md").write_text("Test content")

    yield str(vault)
    # Cleanup happens automatically
```

---

## Code Style

### Python Style Guide

We follow **PEP 8** with some modifications:

- **Line length:** 100 characters (not 80)
- **Indentation:** 4 spaces
- **Quotes:** Double quotes for strings, single for dict keys
- **Type hints:** Encouraged but not required

### Formatting

Use `black` for auto-formatting:

```bash
# Install
pip install black

# Format all files
black src/ tests/

# Check without modifying
black --check src/
```

### Linting

Use `flake8` for linting:

```bash
# Install
pip install flake8

# Lint
flake8 src/ tests/

# With config
flake8 --max-line-length=100 --ignore=E203,W503 src/
```

### Type Checking

Use `mypy` for type checking (optional):

```bash
# Install
pip install mypy

# Check types
mypy src/
```

### Docstrings

Use Google-style docstrings:

```python
def process_message(message: str, context: dict) -> dict:
    """
    Process user message and generate response.

    Args:
        message: User's input message
        context: Conversation context with history and metadata

    Returns:
        Dict containing response, glyph, sources, and metadata

    Raises:
        ValueError: If message is empty
        LLMError: If LLM call fails
    """
    pass
```

---

## Adding Features

### Adding a New Plugin

1. Create plugin file:
   ```python
   # src/plugins/my_plugin.py
   class MyPlugin:
       def __init__(self, config):
           self.config = config

       def process(self, data):
           # Plugin logic
           return modified_data

   def get_my_plugin():
       return MyPlugin()
   ```

2. Add configuration:
   ```yaml
   # config.yaml
   plugins:
     my_plugin:
       enabled: true
       option1: value1
   ```

3. Integrate in chatbot:
   ```python
   # src/chatbot/sovereign_bot.py
   from src.plugins.my_plugin import get_my_plugin

   self.my_plugin = get_my_plugin() if config['plugins']['my_plugin']['enabled'] else None
   ```

4. Add tests:
   ```python
   # tests/test_my_plugin.py
   def test_my_plugin():
       plugin = get_my_plugin()
       result = plugin.process("input")
       assert result is not None
   ```

### Adding a New LLM Backend

To support additional LLM backends (Ollama, vLLM, etc.):

1. Create backend client:
   ```python
   # src/core/ollama_client.py
   class OllamaClient:
       def __init__(self, base_url, model):
           self.base_url = base_url
           self.model = model

       def generate_response(self, messages):
           # Implementation
           pass
   ```

2. Update `get_llm_client()`:
   ```python
   # src/core/llm_client.py
   def get_llm_client(backend="lmstudio"):
       if backend == "ollama":
           from src.core.ollama_client import OllamaClient
           return OllamaClient()
       elif backend == "lmstudio":
           return LMStudioClient()
   ```

3. Add configuration:
   ```yaml
   llm:
     backend: "ollama"  # or "lmstudio", "vllm", etc.
   ```

---

## Common Tasks

### Adding a New Glyph

```yaml
# config.yaml
glyphs:
  my_new_glyph: "⚡"  # Choose unique Unicode symbol
```

```python
# src/mirrordna/glyph_engine.py
# Add logic to select this glyph
if "keyword" in message.lower():
    return self.glyphs["my_new_glyph"]
```

### Customizing System Prompt

```yaml
# config.yaml
system_prompt: |
  You are my custom assistant with specific behaviors...
```

### Adding New RAG Sources

Currently supports Obsidian markdown. To add other sources:

1. Create new RAG adapter:
   ```python
   # src/rag/notion_rag.py
   class NotionRAG:
       def index_documents(self):
           # Fetch from Notion API
           pass
   ```

2. Integrate in chatbot

### Extending the Web UI

```python
# src/ui/gradio_app.py
def create_interface():
    with gr.Blocks() as interface:
        # Add new components
        gr.Textbox(label="New Feature")
        gr.Button("New Button")

    return interface
```

---

## Troubleshooting

### Import Errors

```bash
# Ensure src is in Python path
export PYTHONPATH="${PYTHONPATH}:$(pwd)"

# Or use editable install
pip install -e .
```

### Tests Failing

```bash
# Clear pytest cache
rm -rf .pytest_cache

# Run with verbose errors
pytest -vv --tb=long

# Run single test to isolate
pytest tests/test_smoke.py::TestMockLLMClient -v
```

### Mock Mode Not Working in Tests

```python
# Ensure fixture is used
def test_my_feature(mock_llm_mode):  # Add fixture parameter
    # Now LM_STUDIO_MOCK_MODE is set
    pass
```

---

## Contributing Guidelines

1. **Fork the repository**
2. **Create feature branch** from `main`
3. **Write tests** for new features
4. **Follow code style** (black, flake8)
5. **Update documentation** if needed
6. **Run pre-flight check**: `./check.sh`
7. **Submit pull request** with clear description

### Commit Messages

Follow conventional commits:

```
feat: add Ollama backend support
fix: resolve RAG indexing crash
docs: update configuration guide
test: add smoke tests for glyph engine
chore: upgrade dependencies
```

---

## Resources

- **Python Best Practices:** https://docs.python-guide.org/
- **Gradio Docs:** https://gradio.app/docs/
- **FAISS Tutorial:** https://github.com/facebookresearch/faiss/wiki
- **LangChain Docs:** https://python.langchain.com/

---

**Questions?**

- Check existing issues on GitHub
- Read other docs in `docs/` folder
- Ask in discussions

**Happy coding!**

**Maintained by:** AMOS Dev Twin
**Last Updated:** 2025-11-16
