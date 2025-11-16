"""
Pytest configuration and fixtures for MirrorDNA Playground tests
"""

import os
import sys
import tempfile
import shutil
from pathlib import Path
import pytest

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

@pytest.fixture
def temp_vault():
    """Create a temporary Obsidian vault for testing."""
    temp_dir = tempfile.mkdtemp()
    vault_path = Path(temp_dir) / "test_vault"
    vault_path.mkdir()

    # Create some test markdown files
    (vault_path / "test1.md").write_text("""---
title: Test Document 1
tags: [test, mirrordna]
---

# Test Document 1

This is a test document for RAG testing.
It contains information about MirrorDNA protocol.
""")

    (vault_path / "test2.md").write_text("""---
title: Test Document 2
---

# Python Example

Here's a simple Python function:

```python
def hello():
    return "Hello, MirrorDNA!"
```
""")

    yield str(vault_path)

    # Cleanup
    shutil.rmtree(temp_dir)


@pytest.fixture
def mock_llm_mode():
    """Force mock LLM mode for testing."""
    old_value = os.environ.get('LM_STUDIO_MOCK_MODE')
    os.environ['LM_STUDIO_MOCK_MODE'] = 'true'

    yield

    # Restore
    if old_value is None:
        del os.environ['LM_STUDIO_MOCK_MODE']
    else:
        os.environ['LM_STUDIO_MOCK_MODE'] = old_value


@pytest.fixture
def test_config():
    """Provide test configuration."""
    return {
        'llm': {
            'base_url': 'http://localhost:1234/v1',
            'model': 'mock-llama-3.1-8b',
            'temperature': 0.7,
            'max_tokens': 2048
        },
        'rag': {
            'enabled': False,
            'chunk_size': 500,
            'chunk_overlap': 50,
            'top_k_sources': 3
        }
    }
