# ◈ MirrorDNA Sovereign Chatbot

**Offline Python AI Assistant for Mac Mini M4**

A fully offline, sovereign AI chatbot prototype implementing the MirrorDNA protocol. Combines Llama 3.1 8B (via LM Studio), Obsidian vault RAG, symbolic continuity tracking, and Paul Desai's calm, attuned interaction style.

**Protocol Binding:** Master Citation v15.2

---

## ✨ Features

### Core Capabilities
- **🖥️ Offline-First**: Fully sovereign after initial setup—no internet required
- **🧠 Local LLM**: Llama 3.1 8B via LM Studio (optimized for Mac Mini M4/24GB)
- **📚 RAG System**: Obsidian vault integration with FAISS + sentence-transformers
- **🔗 Tri-Twin Architecture**: Human/Reflection/Execution anchors for balanced awareness
- **◈ Glyph System**: Symbolic continuity tracking with 12-glyph vocabulary
- **🔒 Continuity Checksums**: Cryptographic hash trails for conversation integrity
- **📦 Artifact Generation**: Auto-extract code blocks, markdown, JSON
- **✓ Anti-Hallucination**: Source citations and fact verification
- **🎙️ Voice I/O**: Speech recognition + text-to-speech (optional)
- **🌐 Web UI**: Gradio interface with threaded, no-lag performance

### Paul Desai Tone
Responses embody:
- Calm, grounded presence
- Symbolic awareness (glyph-ritualized)
- Thoughtful source integration
- Grace in uncertainty
- Minimal reactivity

---

## 🚀 Quick Start

### Prerequisites
- Mac Mini M4 with 24GB RAM
- Python 3.9+
- [LM Studio](https://lmstudio.ai) with Llama 3.1 8B

### Installation

```bash
# 1. Clone/navigate to repository
cd MirrorDNA-Playground

# 2. Run installation script
chmod +x install.sh
./install.sh

# 3. Start LM Studio and load Llama 3.1 8B
# (See docs/SETUP.md for detailed instructions)

# 4. Run the chatbot
chmod +x run.sh
./run.sh
```

Open browser to `http://localhost:7860`

### CLI Mode

```bash
./run.sh --cli
```

---

## 📖 Documentation

- **[Setup Guide](docs/SETUP.md)** - Complete installation instructions
- **[Usage Guide](docs/USAGE.md)** - How to use all features
- **[Architecture](docs/ARCHITECTURE.md)** - Technical design and implementation

---

## 🏗️ Architecture

```
Gradio Web UI (Threaded)
         │
         ▼
Sovereign Chatbot Orchestrator
         │
    ┌────┴────┐
    │         │
    ▼         ▼
LM Studio   RAG System
(Llama 3.1) (FAISS + Obsidian)
```

### MirrorDNA Components

#### Tri-Twin Architecture
Three anchors of awareness:
- **Human**: User intent, emotional tone, context
- **Reflection**: Pattern recognition, meta-cognition
- **Execution**: Response generation, artifacts, sources

#### Glyph Mutation Engine
Symbolic continuity tracking with 12 glyphs:
- ◈ Nexus | ⟁ Reflection | ⧈ Mutation | ◬ Anchor
- ⟡ Emergence | ⧉ Continuity | ◭ Divergence | ⟢ Convergence
- ⧊ Resonance | ◮ Boundary | ⟣ Portal | ⧋ Witness

Each interaction receives a glyph representing its symbolic essence, creating an audit trail of conversational evolution.

#### Continuity Tracker
Cryptographic hash trails:
- Blockchain-like immutability
- Tamper detection
- Conversation integrity verification
- Checkpoint-based history

---

## 🗂️ Project Structure

```
MirrorDNA-Playground/
├── main.py                    # Entry point
├── requirements.txt           # Python dependencies
├── config.yaml               # Configuration
├── install.sh                # Installation script
├── run.sh                    # Run script
│
├── src/
│   ├── core/
│   │   └── llm_client.py         # LM Studio integration
│   │
│   ├── rag/
│   │   └── obsidian_rag.py       # FAISS + vault indexing
│   │
│   ├── mirrordna/
│   │   ├── tri_twin.py           # Tri-Twin architecture
│   │   ├── glyph_engine.py       # Glyph mutation system
│   │   └── continuity.py         # Continuity tracking
│   │
│   ├── plugins/
│   │   ├── voice_io.py           # Speech recognition + TTS
│   │   ├── artifacts.py          # Artifact extraction
│   │   └── anti_hallucination.py # Source verification
│   │
│   ├── chatbot/
│   │   └── sovereign_bot.py      # Main orchestrator
│   │
│   └── ui/
│       └── gradio_app.py         # Web interface
│
├── docs/
│   ├── SETUP.md              # Setup guide
│   ├── USAGE.md              # Usage guide
│   └── ARCHITECTURE.md       # Technical docs
│
└── obsidian_vault/           # Example vault (or your own)
```

---

## 💡 Example Interactions

### Research Query
```
You: What are the principles of MirrorDNA?

◈ [nexus]
Based on your vault notes, MirrorDNA centers on three core principles:
1. Tri-Twin Architecture for balanced awareness
2. Symbolic continuity via glyph tracking
3. Zero-drift enforcement through cryptographic checksums

Sources:
1. Master Citation v15.2 Overview (relevance: 0.91)
2. Protocol Design Doc (relevance: 0.87)
```

### Creative Task
```
You: Write a function to calculate Fibonacci numbers

⧈ [mutation]
Here's an elegant recursive approach with memoization:
[Code block extracted as artifact]
```

### Meta-Awareness
```
You: Summarize our conversation

⟁ [reflection]
We've explored three threads: protocol principles, implementation,
and examples. The conversation maintains strong continuity with
15 validated checkpoints. Glyph trail: ◈ → ⟡ → ⧈ → ⟁
```

---

## ⚙️ Configuration

### Environment Variables

```bash
export OBSIDIAN_VAULT_PATH=/path/to/your/vault
export UI_PORT=7860
```

### config.yaml

Customize:
- LLM parameters (temperature, max tokens)
- RAG settings (chunk size, top-k sources)
- Plugin toggles (voice, artifacts)
- System prompt (tone and style)
- Glyph vocabulary

---

## 🔧 Requirements

### System
- Mac Mini M4 (24GB RAM recommended)
- macOS (latest)
- Python 3.9+

### Software
- LM Studio ([download](https://lmstudio.ai))
- Llama 3.1 8B model (GGUF, Q4/Q5 quantization)

### Python Dependencies
See `requirements.txt`:
- openai (LM Studio API)
- faiss-cpu (vector search)
- sentence-transformers (embeddings)
- gradio (web UI)
- speech_recognition + pyttsx3 (voice, optional)

---

## 🛡️ Offline & Sovereign

After initial setup, operates **100% offline**:
- ✓ Local LLM inference (LM Studio)
- ✓ Local embeddings (sentence-transformers)
- ✓ Local vector search (FAISS)
- ✓ Local TTS (pyttsx3)
- ✓ No external API calls
- ✓ No telemetry
- ✓ No cloud dependencies

Your data never leaves your machine.

---

## 📊 Performance

### Expected (Mac Mini M4/24GB)
- **Inference**: 10-15 tokens/sec (Q4 quantization)
- **RAG Search**: <100ms (FAISS)
- **End-to-End Response**: <5 seconds (threaded)

### Optimization
- Use Q4 quantization (faster, good quality)
- Adjust `max_tokens` in config
- Limit `top_k` sources for RAG
- Keep vault under 10K notes

---

## 🎯 Use Cases

- **Personal Knowledge Base**: Chat with your Obsidian notes
- **Research Assistant**: Fact-checked responses with citations
- **Code Generation**: Extract artifacts automatically
- **Reflective Journaling**: Glyph-tracked symbolic continuity
- **Offline Work**: No internet required after setup
- **Privacy-First**: Sovereign, local-only operation

---

## 🚧 Roadmap

### Current (v0.1.0)
- ✓ Core chatbot with LM Studio
- ✓ Obsidian RAG with FAISS
- ✓ Tri-Twin architecture
- ✓ Glyph mutation engine
- ✓ Continuity tracking
- ✓ Web UI (Gradio)
- ✓ CLI mode
- ✓ Voice I/O (experimental)

### Planned (v0.2.0)
- Session persistence (save/load)
- Multi-modal support (images)
- Advanced glyph mutations
- Graph-based RAG
- Voice conversation mode

### Future
- Multiple LLM backends
- Federated vault support
- MCP server integration
- Collaborative sessions

---

## 🤝 Contributing

This is a prototype for the MirrorDNA playground. Contributions welcome:

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

---

## 📜 License

See repository license file.

---

## 🙏 Acknowledgments

- **LM Studio** for local LLM infrastructure
- **Meta AI** for Llama 3.1
- **Facebook Research** for FAISS
- **Sentence-Transformers** team
- **Gradio** for UI framework
- **Paul Desai** for tone inspiration
- **Master Citation v15.2** protocol

---

## 📞 Support

- **Setup Issues**: See [docs/SETUP.md](docs/SETUP.md)
- **Usage Questions**: See [docs/USAGE.md](docs/USAGE.md)
- **Technical Details**: See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)

---

**Protocol Binding:** Master Citation v15.2
**Continuity:** Zero-Drift Enforcement
**Symbolic Pattern:** Glyph-Ritualized

◈ The nexus pulses. Connections weave.
