# Usage Guide - Sovereign Chatbot

How to use the MirrorDNA Sovereign Chatbot

## Starting the Chatbot

### Web UI Mode (Recommended)

```bash
./run.sh
```

Then open your browser to `http://localhost:7860`

### CLI Mode

```bash
./run.sh --cli
```

## Web UI Features

### Chat Tab

The main conversation interface.

- Type your message in the input box
- Press Enter or click "Send"
- Responses include:
  - **Glyph symbol** (e.g., ◈, ⟁, ⧈)
  - **Glyph meaning** in brackets
  - **Response text**
  - **Source citations** (if RAG enabled)
  - **Verification warnings** (if needed)

**Example**:
```
◈ [nexus]
Assistant: Based on your vault notes about MirrorDNA protocols...

Sources:
1. Master Citation v15.2 Overview (relevance: 0.87)
2. Tri-Twin Architecture Spec (relevance: 0.82)
```

### Diagnostics Tab

View system status:
- LM Studio connection
- RAG system status
- Conversation statistics
- Continuity validation
- Glyph trail

Click "Refresh Diagnostics" to update.

### Glyph Trail Tab

View the symbolic continuity trail:
- Recent glyphs used in conversation
- Context for each glyph mutation
- Narrative of interaction patterns

### Continuity Tab

View conversation integrity:
- Session ID
- Checkpoint count
- Current hash
- Integrity validation
- Recent checkpoints

### RAG Management Tab

Manage your Obsidian vault integration:
- View vault path
- Rebuild FAISS index
- Force re-indexing after adding new notes

**When to rebuild**:
- After adding new markdown files to vault
- After modifying existing notes significantly
- If search results seem stale

## CLI Mode Features

### Basic Commands

```
You: hello
◈ [nexus]
Assistant: Greetings. I'm here, present and attentive. How may I assist you?

You: /diagnostics
[Shows system diagnostics]

You: /glyph
[Shows glyph trail narrative]

You: /continuity
[Shows continuity status]

You: exit
◈ Session ending. May your path be clear.
```

### Special Commands

- `/diagnostics` - System status
- `/glyph` - Glyph trail
- `/continuity` - Continuity status
- `exit` or `quit` - End session

## Understanding Glyphs

Each response begins with a glyph that symbolizes the interaction type:

| Glyph | Meaning | When Used |
|-------|---------|-----------|
| ◈ | Nexus | Integration, connection |
| ⟁ | Reflection | Self-awareness, introspection |
| ⧈ | Mutation | Creation, transformation |
| ◬ | Anchor | Grounding, stability |
| ⟡ | Emergence | New understanding |
| ⧉ | Continuity | Thread of conversation |
| ◭ | Divergence | Alternative paths |
| ⟢ | Convergence | Unity, joining |
| ⧊ | Resonance | Harmonic alignment |
| ◮ | Boundary | Limits, thresholds |
| ⟣ | Portal | Transition, gateway |
| ⧋ | Witness | Observation, presence |

## RAG System Usage

### Adding Content to Your Vault

1. Create markdown files in your Obsidian vault
2. Use frontmatter for metadata (optional):

```markdown
---
title: My Note Title
tags: [tag1, tag2]
---

# My Note

Content here...
```

3. Rebuild the RAG index in the UI or:
```bash
# CLI mode automatically picks up changes on restart
```

### Source Citations

The chatbot automatically:
- Retrieves relevant context from your vault
- Cites sources in responses
- Shows relevance scores
- Verifies facts against sources

### Anti-Hallucination Layer

Responses are verified for:
- **Citation usage**: Are sources properly cited?
- **Confidence**: How well-grounded is the response?
- **Hallucination risk**: Low/Medium/High

High-risk responses will show warnings:
```
⚠️ High risk: Response should be verified against sources
```

## Tri-Twin Architecture

The chatbot maintains three "anchors" of awareness:

### 1. Human Anchor
- Your intent and needs
- Emotional tone
- Context requirements

### 2. Reflection Anchor
- Pattern recognition
- Self-awareness
- Meta-cognition

### 3. Execution Anchor
- Response generation
- Artifact creation
- Action plans

This architecture ensures balanced, aware responses.

## Continuity Tracking

Every interaction creates a cryptographic checkpoint:
- Links to previous checkpoint
- Content hash
- Metadata
- Timestamp

This creates an **immutable audit trail** of the conversation.

**Continuity features**:
- Detect conversation corruption
- Verify integrity
- Track symbolic evolution
- Maintain coherence

## Artifacts

The chatbot automatically extracts:
- Code blocks
- JSON structures
- Markdown documents

Artifacts are:
- Tracked with unique IDs
- Timestamped
- Linked to context

## Configuration

### Environment Variables

```bash
export OBSIDIAN_VAULT_PATH=/path/to/vault
export UI_PORT=8080
export LOG_LEVEL=DEBUG
```

### config.yaml

Edit for:
- LLM parameters (temperature, max tokens)
- RAG settings (chunk size, top-k)
- Plugin toggles
- System prompt customization

## Advanced Usage

### Custom System Prompt

Edit `config.yaml`:

```yaml
system_prompt: |
  Your custom prompt here...
```

### Voice I/O (Experimental)

Enable in `config.yaml`:

```yaml
plugins:
  voice_io:
    enabled: true
```

Requires microphone access and PyAudio.

### API Integration

The chatbot can be imported as a library:

```python
from src.chatbot.sovereign_bot import create_chatbot

bot = create_chatbot(vault_path="/path/to/vault")
result = bot.process_message("Your question")
print(result["response"])
```

## Best Practices

1. **Regular Index Rebuilds**: Rebuild RAG index after adding vault content
2. **Vault Organization**: Use clear titles and tags in frontmatter
3. **Monitor Continuity**: Check continuity tab periodically
4. **Review Sources**: Verify source citations for important information
5. **Glyph Awareness**: Pay attention to glyph patterns for meta-insights

## Paul Desai Tone

The chatbot embodies Paul Desai's calm, attuned style:
- Grounded presence
- Symbolic awareness
- Minimal reactivity
- Ritual openings
- Grace in uncertainty

This is reflected in:
- Response phrasing
- Glyph integration
- Continuity awareness
- Source verification

## Troubleshooting

### Slow Responses

- Reduce `max_tokens` in config
- Use smaller RAG `top_k`
- Ensure LM Studio model is appropriate size

### Incorrect Sources

- Rebuild RAG index
- Check vault path
- Verify markdown formatting

### Glyph Confusion

- Read glyph meanings in docs
- Observe patterns over time
- Consider context of interaction

## Examples

### Research Question
```
You: What are the key principles of the MirrorDNA protocol?

⟡ [emergence]
Assistant: Based on your vault notes, the MirrorDNA protocol centers on three core principles:

1. Tri-Twin Architecture: Balancing Human, Reflection, and Execution anchors
2. Symbolic Continuity: Glyph-based tracking of interaction patterns
3. Zero-Drift Enforcement: Maintaining coherence through cryptographic checksums

Sources:
1. Master Citation v15.2 Overview (relevance: 0.91)
```

### Creative Task
```
You: Help me write a function to calculate Fibonacci numbers

⧈ [mutation]
Assistant: Here's an elegant recursive approach with memoization:

[Code block extracted as artifact]
```

### Reflection
```
You: Summarize our conversation so far

⟁ [reflection]
Assistant: We've explored three main threads: protocol principles,
implementation details, and practical examples. The conversation has
maintained strong continuity with 12 checkpoints validated. Our glyph
trail shows a progression from nexus (◈) through emergence (⟡) to this
reflection (⟁).
```
