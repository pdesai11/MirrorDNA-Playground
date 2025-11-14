# Architecture - Sovereign Chatbot

Technical architecture and design decisions

## Overview

The Sovereign Chatbot is a fully offline Python-based AI assistant that implements the MirrorDNA protocol. It combines local LLM inference, RAG (Retrieval-Augmented Generation), and symbolic continuity tracking.

## System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     Gradio Web UI                           │
│                   (Threaded for No-Lag)                     │
└────────────────────┬────────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              Sovereign Chatbot Orchestrator                 │
│                                                             │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐    │
│  │  Tri-Twin    │  │    Glyph     │  │  Continuity  │    │
│  │ Architecture │  │    Engine    │  │   Tracker    │    │
│  └──────────────┘  └──────────────┘  └──────────────┘    │
└────────────────────┬────────────────────────────────────────┘
                     │
         ┌───────────┴────────────┐
         │                        │
         ▼                        ▼
┌─────────────────┐      ┌─────────────────┐
│   LLM Client    │      │   RAG System    │
│  (LM Studio)    │      │ (FAISS + S-T)   │
└─────────────────┘      └─────────────────┘
         │                        │
         ▼                        ▼
┌─────────────────┐      ┌─────────────────┐
│ Llama 3.1 8B    │      │ Obsidian Vault  │
│   (Offline)     │      │   (Markdown)    │
└─────────────────┘      └─────────────────┘
```

## Core Components

### 1. LLM Client (`src/core/llm_client.py`)

**Purpose**: Interface to LM Studio's local API server

**Features**:
- OpenAI-compatible API
- Connection checking
- Error handling
- Conversation history management

**Technology**:
- Llama 3.1 8B via LM Studio
- HTTP requests to localhost:1234
- Streaming support (optional)

**Design Decisions**:
- Used OpenAI-compatible API for portability
- Singleton pattern for connection reuse
- Generous timeouts for local inference

### 2. RAG System (`src/rag/obsidian_rag.py`)

**Purpose**: Semantic search over Obsidian vault

**Features**:
- Markdown file parsing with frontmatter
- Text chunking with overlap
- FAISS vector indexing
- Semantic search with similarity scores
- Source citation tracking

**Technology**:
- FAISS (Facebook AI Similarity Search)
- sentence-transformers (all-MiniLM-L6-v2)
- python-frontmatter for metadata

**Design Decisions**:
- Chunk size: 500 words (balances context vs. precision)
- Overlap: 50 words (maintains continuity)
- L2 distance metric (fast, effective)
- Index persistence (avoid rebuilding)

**Process Flow**:
```
Vault Files → Parse Markdown → Chunk Text → Generate Embeddings
                                                  ↓
User Query → Query Embedding → FAISS Search → Top-K Results
                                                  ↓
                                        Format Context + Citations
```

### 3. Tri-Twin Architecture (`src/mirrordna/tri_twin.py`)

**Purpose**: Three-anchor awareness system

**Anchors**:

1. **Human Anchor**
   - User intent
   - Emotional tone
   - Context needs
   - Timestamp

2. **Reflection Anchor**
   - Pattern recognition
   - Meta-cognition
   - Emotional assessment
   - Continuity check

3. **Execution Anchor**
   - Response generation
   - Artifact tracking
   - Source citations
   - Completion status

**State Management**:
- Immutable state snapshots
- Continuity hashing
- History tracking
- Context extraction for LLM

**Design Rationale**:
The Tri-Twin architecture ensures balanced AI interaction by maintaining:
- User-centric awareness (Human)
- Self-awareness (Reflection)
- Action-oriented execution (Execution)

### 4. Glyph Mutation Engine (`src/mirrordna/glyph_engine.py`)

**Purpose**: Symbolic continuity tracking

**Glyph System**:
- 12 core glyphs from MirrorDNA vocabulary
- Symbolic meaning for each interaction type
- Mutation based on context
- Chain of glyph states

**Features**:
- Intent-based glyph selection
- Cryptographic continuity hashing
- Audit trail validation
- Ritual openings (Paul Desai tone)

**Hash Chain**:
```
Genesis → Glyph₁ → Glyph₂ → Glyph₃ → ...
   ↓         ↓        ↓        ↓
Hash₀    Hash₁    Hash₂    Hash₃
   │         │        │        │
   └─────────┴────────┴────────┴──→ Immutable Trail
```

**Design Decisions**:
- SHA256 hashing (truncated to 16 chars)
- Predecessor linking
- Metadata per glyph state
- Human-readable narratives

### 5. Continuity Tracker (`src/mirrordna/continuity.py`)

**Purpose**: Cryptographic conversation integrity

**Checkpoints**:
- Data hash
- Previous checkpoint hash
- Timestamp
- Session ID
- Metadata

**Features**:
- Genesis checkpoint initialization
- Interaction checkpointing
- Chain validation
- Integrity auditing
- Export capability

**Design Rationale**:
Creates blockchain-like immutability for conversation history,
ensuring:
- Tamper detection
- Conversation coherence
- Audit capability
- Historical traceability

### 6. Anti-Hallucination Layer (`src/plugins/anti_hallucination.py`)

**Purpose**: Fact-checking and source verification

**Verification**:
- Citation extraction
- Source usage checking
- Confidence calculation
- Hallucination risk assessment

**Risk Factors**:
- Absence of sources
- Specific claims without citations
- Hedging language patterns
- Confidence thresholds

**Confidence Score**:
```python
confidence = base (0.5)
           + source_boost (0-0.2)
           + citation_boost (0-0.2)
           - hedging_penalty (0-0.2)
```

**Design Decisions**:
- Conservative confidence estimation
- Automatic citation injection (optional)
- Risk warnings for users
- Source recommendation system

### 7. Artifact Generator (`src/plugins/artifacts.py`)

**Purpose**: Extract and track generated content

**Artifact Types**:
- Code blocks (with language tagging)
- JSON structures
- Markdown documents
- Text artifacts

**Features**:
- Regex-based extraction
- Unique artifact IDs
- Metadata tracking
- Formatted display

**Design Rationale**:
Separates generated content from conversational flow,
making it easy to:
- Track created artifacts
- Export for use
- Reference in future interactions

### 8. Voice I/O (`src/plugins/voice_io.py`)

**Purpose**: Optional voice interaction

**Input**:
- speech_recognition library
- Google Cloud Speech (online)
- CMU Sphinx (offline fallback)
- Ambient noise calibration

**Output**:
- pyttsx3 library
- Fully offline TTS
- Configurable voice/rate/volume
- Threaded for non-blocking

**Design Decisions**:
- Disabled by default (privacy)
- Graceful degradation (online → offline)
- Queue-based speech for thread safety

## Data Flow

### Query Processing Pipeline

```
User Input
    │
    ▼
Tri-Twin: Initialize State
    │
    ├─→ Human Anchor: Capture intent
    ├─→ Reflection Anchor: Analyze patterns
    └─→ Execution Anchor: Prepare response
    │
    ▼
Glyph Engine: Mutate Symbol
    │
    ▼
RAG System: Retrieve Context
    │
    ├─→ Embed query
    ├─→ Search FAISS index
    └─→ Return top-k sources
    │
    ▼
LLM Client: Generate Response
    │
    ├─→ Build messages (system + history + context)
    ├─→ Call LM Studio API
    └─→ Receive response
    │
    ▼
Anti-Hallucination: Verify
    │
    ├─→ Check citations
    ├─→ Calculate confidence
    └─→ Inject sources if needed
    │
    ▼
Artifact Generator: Extract
    │
    └─→ Parse code/markdown/json
    │
    ▼
Tri-Twin: Update Execution
    │
    └─→ Store response + artifacts
    │
    ▼
Continuity: Checkpoint
    │
    └─→ Create hash-linked checkpoint
    │
    ▼
Return Response
```

## Technology Stack

### Core
- **Python 3.9+**: Main language
- **LM Studio**: Local LLM server
- **Llama 3.1 8B**: Language model

### RAG
- **FAISS**: Vector similarity search
- **sentence-transformers**: Text embeddings
- **langchain**: RAG utilities

### UI
- **Gradio**: Web interface
- **Threading**: Non-blocking inference

### Voice (Optional)
- **speech_recognition**: Voice input
- **pyttsx3**: Text-to-speech output

### Utilities
- **cryptography**: Hashing for continuity
- **python-frontmatter**: Markdown parsing
- **pyyaml**: Configuration

## Design Principles

### 1. Offline-First
- All operations work without internet (post-setup)
- Local LLM inference
- Local embeddings
- Offline TTS

### 2. Sovereignty
- No external API calls
- No telemetry
- No cloud dependencies
- User data stays local

### 3. Transparency
- Source citations
- Confidence scores
- Continuity tracking
- Audit trails

### 4. Modularity
- Pluggable components
- Clear interfaces
- Singleton patterns
- Factory functions

### 5. Performance
- Threaded UI
- FAISS indexing
- Efficient embeddings
- Index persistence

### 6. Paul Desai Tone
- Calm, attuned responses
- Glyph ritualization
- Symbolic awareness
- Grounded presence

## Scalability Considerations

### Current Limitations
- Single-user
- Single-session
- 24GB RAM requirement
- CPU/GPU inference speed

### Potential Improvements
- Multi-session support
- Session persistence
- Distributed RAG
- GPU acceleration
- Larger context windows

## Security

### Threat Model
- **Trust**: User has full control
- **Privacy**: All data local
- **Integrity**: Continuity checksums

### Security Features
- No network exposure (by default)
- Local-only binding (127.0.0.1)
- Immutable conversation logs
- Tamper detection

### Future Enhancements
- Encrypted conversation logs
- Vault encryption
- Signed checkpoints
- Access control

## Testing Strategy

### Unit Tests
- Component isolation
- Mock LLM responses
- Mock RAG results

### Integration Tests
- Full pipeline
- End-to-end queries
- Error scenarios

### Manual Testing
- UI responsiveness
- Voice I/O
- RAG accuracy
- Continuity validation

## Performance Benchmarks

### Target Performance (Mac Mini M4/24GB)
- **Inference**: 10-15 tokens/sec (Llama 3.1 8B Q4)
- **RAG Search**: <100ms (FAISS)
- **Embedding**: ~500ms (sentence-transformers)
- **UI Response**: <5s total (threaded)

### Optimization Tips
- Use Q4 quantization (vs Q5/Q8)
- Reduce `max_tokens` if needed
- Limit `top_k` sources
- Keep vault under 10K notes

## Future Enhancements

### Planned
- Session persistence/save/load
- Voice conversation mode
- Multi-modal support (images)
- Advanced glyph mutations
- Graph-based RAG

### Experimental
- Multiple LLM support
- Federated vaults
- Collaborative sessions
- MCP server integration
