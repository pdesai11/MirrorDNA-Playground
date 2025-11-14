# Setup Guide - Sovereign Chatbot

Complete setup instructions for Mac Mini M4 / 24GB RAM

## Prerequisites

- **Mac Mini M4** with 24GB RAM
- **macOS** (latest recommended)
- **Python 3.9+** installed
- **LM Studio** for running Llama 3.1 8B locally

## Installation Steps

### 1. Install LM Studio

1. Download LM Studio from [lmstudio.ai](https://lmstudio.ai)
2. Install and launch the application
3. Go to the **Models** tab
4. Search for "llama-3.1-8b-instruct" or similar
5. Download the model (choose GGUF format, Q4 or Q5 quantization recommended for 24GB RAM)

### 2. Start LM Studio Server

1. In LM Studio, go to the **Local Server** tab
2. Select the Llama 3.1 8B model you downloaded
3. Click **Start Server**
4. Verify it's running on `http://localhost:1234`

### 3. Clone/Setup Repository

```bash
cd /path/to/MirrorDNA-Playground
```

### 4. Run Installation Script

```bash
chmod +x install.sh
./install.sh
```

This will:
- Create a virtual environment
- Install all Python dependencies
- Set up example Obsidian vault
- Display next steps

### 5. (Optional) Configure Obsidian Vault

If you want to use your existing Obsidian vault:

```bash
export OBSIDIAN_VAULT_PATH=/path/to/your/vault
```

Or edit `.env` file:

```bash
cp .env.example .env
# Edit .env and set OBSIDIAN_VAULT_PATH
```

### 6. Run the Chatbot

**Web UI mode** (recommended):
```bash
chmod +x run.sh
./run.sh
```

**CLI mode**:
```bash
./run.sh --cli
```

**Custom port**:
```bash
./run.sh --port 8080
```

## Verification

After starting, you should see:

```
═══════════════════════════════════════════════════════════
              ◈ SOVEREIGN CHATBOT ◈
         Offline AI Assistant with MirrorDNA
         Protocol: Master Citation v15.2
═══════════════════════════════════════════════════════════

Initializing Sovereign Chatbot...
✓ Sovereign Chatbot ready
◈ The nexus pulses. Connections weave.

Launching Sovereign Chatbot Web UI
Local URL: http://127.0.0.1:7860
```

## Troubleshooting

### LM Studio Not Connected

**Symptom**: "Warning: LM Studio not connected"

**Solution**:
1. Ensure LM Studio is running
2. Check that local server is started
3. Verify port is 1234
4. Test with: `curl http://localhost:1234/v1/models`

### RAG System Disabled

**Symptom**: "Warning: Vault path not found"

**Solution**:
1. Set `OBSIDIAN_VAULT_PATH` environment variable
2. Or use `--vault` flag: `./run.sh --vault /path/to/vault`
3. Or use the default `./obsidian_vault` directory

### Import Errors

**Symptom**: `ModuleNotFoundError`

**Solution**:
```bash
source venv/bin/activate  # Activate virtual environment
pip install -r requirements.txt
```

### Memory Issues

**Symptom**: Slow inference or system freezing

**Solution**:
1. Close other applications
2. Use a smaller quantization of Llama 3.1 (Q4 instead of Q5)
3. Reduce `max_tokens` in `config.yaml`

### PyAudio Installation Issues (Voice I/O)

**Symptom**: PyAudio fails to install

**Solution** (macOS):
```bash
brew install portaudio
pip install pyaudio
```

Voice I/O is optional and disabled by default.

## Configuration

Edit `config.yaml` to customize:

- LLM settings (temperature, max tokens)
- RAG parameters (chunk size, top-k)
- UI preferences
- Plugin settings
- System prompt

## Next Steps

See [USAGE.md](USAGE.md) for usage instructions and examples.
