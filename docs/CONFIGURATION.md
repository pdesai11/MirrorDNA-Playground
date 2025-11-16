# Configuration Guide

This document explains all configuration options for the MirrorDNA Playground and how different configuration sources interact.

## Table of Contents

- [Configuration Precedence](#configuration-precedence)
- [Configuration Sources](#configuration-sources)
- [Configuration Options](#configuration-options)
- [Environment Variables](#environment-variables)
- [Examples](#examples)
- [Troubleshooting](#troubleshooting)

---

## Configuration Precedence

The application loads configuration from multiple sources. When the same setting is defined in multiple places, the following precedence order applies (highest to lowest):

```
1. Command-line arguments (--port, --vault, --cli, etc.)
   ↓
2. Environment variables (LM_STUDIO_URL, OBSIDIAN_VAULT_PATH, etc.)
   ↓
3. .env file (if present)
   ↓
4. config.yaml
   ↓
5. Hard-coded defaults in the code
```

**Example:** If you set `UI_PORT=8080` in your `.env` file but pass `--port 9000` on the command line, the application will use port 9000.

---

## Configuration Sources

### 1. Command-Line Arguments

Passed directly when running the application:

```bash
python main.py --vault /path/to/vault --port 8080 --cli
```

**Available Arguments:**

| Argument | Type | Description | Default |
|----------|------|-------------|---------|
| `--vault PATH` | string | Path to Obsidian vault | `./obsidian_vault` or `$OBSIDIAN_VAULT_PATH` |
| `--port PORT` | integer | Web UI port number | `7860` |
| `--cli` | flag | Run in CLI mode instead of web UI | `false` |
| `--no-rag` | flag | Disable RAG system | `false` |

### 2. Environment Variables

Set in your shell or in a `.env` file:

```bash
export LM_STUDIO_URL=http://localhost:1234/v1
export OBSIDIAN_VAULT_PATH=/Users/me/Documents/Vault
export UI_PORT=7860
```

See [Environment Variables](#environment-variables) section for complete list.

### 3. .env File

Create a `.env` file in the project root (copy from `.env.example`):

```bash
# .env
LM_STUDIO_URL=http://localhost:1234/v1
LM_STUDIO_MODEL=llama-3.1-8b
LM_STUDIO_MOCK_MODE=false
OBSIDIAN_VAULT_PATH=./obsidian_vault
UI_PORT=7860
UI_HOST=127.0.0.1
LOG_LEVEL=INFO
```

**Important:** The `.env` file is gitignored to prevent committing secrets.

### 4. config.yaml

The main configuration file with all settings:

```yaml
llm:
  base_url: "http://localhost:1234/v1"
  model: "llama-3.1-8b"
  temperature: 0.7
  max_tokens: 2048

rag:
  enabled: true
  vault_path: "./obsidian_vault"
  embedding_model: "all-MiniLM-L6-v2"
  chunk_size: 500
  chunk_overlap: 50
  top_k_sources: 3
```

See [Configuration Options](#configuration-options) for complete reference.

---

## Configuration Options

### LLM Configuration

Controls the language model behavior:

```yaml
llm:
  base_url: "http://localhost:1234/v1"    # LM Studio API endpoint
  model: "llama-3.1-8b"                   # Model identifier
  temperature: 0.7                         # Randomness (0.0-1.0)
  max_tokens: 2048                        # Maximum response length
```

**Environment Variable Overrides:**
- `LM_STUDIO_URL` → `llm.base_url`
- `LM_STUDIO_MODEL` → `llm.model`
- `LM_STUDIO_MOCK_MODE` → Enables mock mode (special)

### RAG Configuration

Controls the Retrieval-Augmented Generation system:

```yaml
rag:
  enabled: true                           # Enable/disable RAG
  vault_path: "./obsidian_vault"         # Path to markdown files
  embedding_model: "all-MiniLM-L6-v2"    # Sentence transformer model
  chunk_size: 500                         # Characters per chunk
  chunk_overlap: 50                       # Overlap between chunks
  top_k_sources: 3                        # Number of sources to retrieve
```

**Environment Variable Overrides:**
- `OBSIDIAN_VAULT_PATH` → `rag.vault_path`

### MirrorDNA Protocol

Controls MirrorDNA-specific features:

```yaml
mirrordna:
  protocol_version: "Master Citation v15.2"
  enable_tri_twin: true                  # Tri-Twin architecture
  enable_glyph_engine: true              # Glyph mutation system
  enable_continuity_tracking: true       # Continuity checksums
```

### Plugins

Optional plugin configuration:

```yaml
plugins:
  voice_io:
    enabled: false                        # Voice input/output
    language: "en-US"
    speech_rate: 175
    volume: 0.9

  artifacts:
    enabled: true                         # Extract code blocks
    extract_code_blocks: true
    extract_json: true

  anti_hallucination:
    enabled: true                         # Fact verification
    confidence_threshold: 0.6
    require_citations: false
```

### UI Configuration

Web and CLI interface settings:

```yaml
ui:
  mode: "web"                             # "web" or "cli"
  web:
    host: "127.0.0.1"                    # Bind address
    port: 7860                            # Port number
    share: false                          # Public Gradio link
  cli:
    show_diagnostics_on_start: true
    show_sources: true
```

**Environment Variable Overrides:**
- `UI_HOST` → `ui.web.host`
- `UI_PORT` → `ui.web.port`

### System Prompt

Customize the AI's behavior and tone:

```yaml
system_prompt: |
  You are a sovereign AI assistant, calm and attuned to the user's needs.

  Your responses embody:
  - Clarity and precision
  - Mindful awareness of context
  - Symbolic resonance with the MirrorDNA protocol
  ...
```

### Glyph Vocabulary

Define or customize glyphs:

```yaml
glyphs:
  nexus: "◈"       # Connection point, integration
  reflection: "⟁"  # Mirror, self-awareness
  mutation: "⧈"    # Transformation, evolution
  ...
```

### Logging

Configure logging behavior:

```yaml
logging:
  level: "INFO"                           # DEBUG, INFO, WARNING, ERROR
  save_conversations: true
  conversation_log_path: "./logs/conversations"
  save_continuity_trail: true
  continuity_log_path: "./logs/continuity"
```

**Environment Variable Overrides:**
- `LOG_LEVEL` → `logging.level`

---

## Environment Variables

Complete reference of environment variables:

### Core Configuration

| Variable | Type | Description | Default |
|----------|------|-------------|---------|
| `LM_STUDIO_URL` | string | LM Studio API endpoint | `http://localhost:1234/v1` |
| `LM_STUDIO_MODEL` | string | Model name | `llama-3.1-8b` |
| `LM_STUDIO_MOCK_MODE` | boolean | Use mock LLM (true/false) | `false` |
| `OBSIDIAN_VAULT_PATH` | string | Path to Obsidian vault | `./obsidian_vault` |

### UI Configuration

| Variable | Type | Description | Default |
|----------|------|-------------|---------|
| `UI_HOST` | string | Web UI bind address | `127.0.0.1` |
| `UI_PORT` | integer | Web UI port | `7860` |

### Logging

| Variable | Type | Description | Default |
|----------|------|-------------|---------|
| `LOG_LEVEL` | string | Log verbosity (DEBUG/INFO/WARNING/ERROR) | `INFO` |

---

## Examples

### Example 1: Development Mode (Mock LLM)

```bash
# .env
LM_STUDIO_MOCK_MODE=true
LOG_LEVEL=DEBUG
UI_PORT=7860
```

```bash
./run.sh
# App runs without LM Studio requirement
```

### Example 2: Production with Custom Vault

```bash
# .env
LM_STUDIO_URL=http://localhost:1234/v1
LM_STUDIO_MODEL=llama-3.1-8b-instruct
OBSIDIAN_VAULT_PATH=/Users/paul/Documents/MyVault
UI_HOST=0.0.0.0  # Allow external access
UI_PORT=80
LOG_LEVEL=WARNING
```

### Example 3: Override for Single Run

```bash
# Use different port without changing .env
UI_PORT=8888 ./run.sh

# Or with command-line args
./run.sh --port 8888 --vault ~/other-vault
```

### Example 4: Multiple Environments

Create environment-specific files:

```bash
# .env.development
LM_STUDIO_MOCK_MODE=true
LOG_LEVEL=DEBUG

# .env.production
LM_STUDIO_MOCK_MODE=false
LOG_LEVEL=WARNING
UI_HOST=0.0.0.0
```

Load specific environment:

```bash
# Development
cp .env.development .env
./run.sh

# Production
cp .env.production .env
./run.sh
```

### Example 5: Docker Environment

```bash
# docker-compose.yml
environment:
  - LM_STUDIO_URL=http://host.docker.internal:1234/v1
  - LM_STUDIO_MOCK_MODE=false
  - OBSIDIAN_VAULT_PATH=/app/vault
  - UI_HOST=0.0.0.0
  - UI_PORT=7860
```

---

## Troubleshooting

### Configuration Not Taking Effect

**Problem:** Changed a setting but the app still uses old value

**Solutions:**
1. Check precedence order (CLI args > env vars > .env > config.yaml)
2. Ensure `.env` is in project root
3. Restart the application completely
4. Clear any cached environment variables:
   ```bash
   unset LM_STUDIO_URL  # etc.
   ```

### .env File Not Loaded

**Problem:** Settings in `.env` are ignored

**Checklist:**
- File is named exactly `.env` (not `.env.txt`)
- File is in project root directory
- No syntax errors (no spaces around `=`)
- Application has read permissions

### Mock Mode Not Working

**Problem:** `LM_STUDIO_MOCK_MODE=true` doesn't enable mock mode

**Solutions:**
1. Ensure exact syntax:
   ```bash
   LM_STUDIO_MOCK_MODE=true  # Lowercase 'true'
   ```
2. Check environment:
   ```bash
   echo $LM_STUDIO_MOCK_MODE
   ```
3. Try exporting:
   ```bash
   export LM_STUDIO_MOCK_MODE=true
   ./run.sh
   ```

### Port Already in Use

**Problem:** `Address already in use` error

**Solutions:**
1. Use different port:
   ```bash
   ./run.sh --port 8080
   ```
2. Find and kill existing process:
   ```bash
   lsof -ti:7860 | xargs kill -9
   ```
3. Change default in config.yaml or .env

### Vault Not Found

**Problem:** RAG features disabled, vault not detected

**Solutions:**
1. Check path is absolute or relative to project root
2. Verify directory exists:
   ```bash
   ls -la $OBSIDIAN_VAULT_PATH
   ```
3. Check permissions:
   ```bash
   chmod +r obsidian_vault/*.md
   ```

---

## Advanced Configuration

### Custom Config File Location

Not currently supported, but you can:

```bash
# Symlink
ln -s /path/to/my/config.yaml config.yaml

# Or copy
cp /path/to/my/config.yaml config.yaml
```

### Per-User Configuration

Create user-specific overrides:

```bash
# ~/.mirrordna.env
OBSIDIAN_VAULT_PATH=$HOME/Documents/Vault
UI_PORT=7860

# Source in shell profile
echo "source ~/.mirrordna.env" >> ~/.bashrc
```

### Configuration Validation

Run pre-flight check to validate:

```bash
./check.sh
```

This verifies:
- All required config files exist
- Environment variables are set correctly
- Values are valid (e.g., port in range, paths exist)

---

## Best Practices

1. **Use .env for secrets and local settings**
   - API keys, vault paths, ports
   - Don't commit `.env` to git

2. **Use config.yaml for shared settings**
   - Default behaviors, prompts, glyph vocabulary
   - Commit to git for team consistency

3. **Use command-line args for one-off overrides**
   - Testing different ports or vaults
   - Quick experiments

4. **Document your configuration**
   - Add comments to config.yaml
   - Include `.env.example` for teammates

5. **Validate before deploying**
   - Run `./check.sh`
   - Test in mock mode first
   - Review logs for warnings

---

**Need Help?**

- Check `.env.example` for template
- Run `./check.sh` for diagnostics
- See `docs/DEVELOPMENT.md` for advanced topics

**Maintained by:** AMOS Dev Twin
**Last Updated:** 2025-11-16
