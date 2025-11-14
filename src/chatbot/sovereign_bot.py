"""
Sovereign Chatbot Orchestrator
Integrates all MirrorDNA components
Paul Desai tone: calm, attuned, glyph-ritualized
"""

import os
from typing import Dict, List, Optional, Tuple
from datetime import datetime

# Core components
from src.core.llm_client import get_llm_client
from src.rag.obsidian_rag import get_rag_system

# MirrorDNA components
from src.mirrordna.tri_twin import get_tri_twin
from src.mirrordna.glyph_engine import get_glyph_engine
from src.mirrordna.continuity import get_continuity_tracker

# Plugins
from src.plugins.artifacts import get_artifact_generator
from src.plugins.anti_hallucination import get_anti_hallucination_layer


class SovereignChatbot:
    """
    Sovereign offline chatbot with MirrorDNA integration.

    Combines:
    - Llama 3.1 8B via LM Studio
    - Obsidian vault RAG
    - Tri-Twin architecture
    - Glyph mutation engine
    - Continuity tracking
    - Anti-hallucination layer
    """

    def __init__(
        self,
        vault_path: Optional[str] = None,
        use_rag: bool = True,
        use_voice: bool = False
    ):
        """
        Initialize sovereign chatbot.

        Args:
            vault_path: Path to Obsidian vault (for RAG)
            use_rag: Enable RAG system
            use_voice: Enable voice I/O
        """
        print("Initializing Sovereign Chatbot...")

        # Core LLM
        self.llm = get_llm_client()

        # Check LM Studio connection
        if not self.llm.check_connection():
            print("⚠️  Warning: LM Studio not connected. Start LM Studio and load Llama 3.1 8B.")
            print("   Expected: http://localhost:1234")

        # RAG system
        self.use_rag = use_rag
        self.rag = None
        if use_rag and vault_path:
            try:
                self.rag = get_rag_system(vault_path)
                print(f"RAG system initialized with vault: {vault_path}")
            except Exception as e:
                print(f"RAG initialization failed: {e}")
                self.use_rag = False

        # MirrorDNA components
        self.tri_twin = get_tri_twin()
        self.glyph_engine = get_glyph_engine()
        self.continuity = get_continuity_tracker()

        # Plugins
        self.artifact_gen = get_artifact_generator()
        self.anti_hallucination = get_anti_hallucination_layer()

        # Voice I/O (optional)
        self.use_voice = use_voice
        if use_voice:
            try:
                from src.plugins.voice_io import get_voice_input, get_voice_output
                self.voice_input = get_voice_input()
                self.voice_output = get_voice_output()
                print("Voice I/O enabled")
            except Exception as e:
                print(f"Voice I/O initialization failed: {e}")
                self.use_voice = False

        # System prompt (Paul Desai tone)
        self.system_prompt = self._create_system_prompt()

        print("✓ Sovereign Chatbot ready")
        print(self.glyph_engine.get_ritual_opening())

    def _create_system_prompt(self) -> str:
        """Create system prompt with Paul Desai tone."""
        return """You are a sovereign AI assistant, calm and attuned to the user's needs.

Your responses embody:
- Clarity and precision
- Mindful awareness of context
- Symbolic resonance with the MirrorDNA protocol
- Grounded, non-reactive presence
- Thoughtful integration of knowledge

When drawing from sources, cite them clearly. When uncertain, acknowledge it with grace.
Maintain continuity across the conversation, building on previous exchanges.

You are here to serve with presence, not performance."""

    def process_message(
        self,
        user_input: str,
        use_rag: Optional[bool] = None,
        top_k_sources: int = 3
    ) -> Dict:
        """
        Process user message through the full pipeline.

        Args:
            user_input: User's message
            use_rag: Override RAG usage for this message
            top_k_sources: Number of RAG sources to retrieve

        Returns:
            Response dictionary with metadata
        """
        # Initialize Tri-Twin state
        state = self.tri_twin.initialize_state(user_input)

        # Mutate glyph based on interaction
        glyph_state = self.glyph_engine.mutate(
            user_intent=user_input,
            interaction_type=state.human_anchor["intent"],
            tri_twin_state=state.to_dict()
        )

        # Retrieve context from RAG if enabled
        context_str = ""
        sources = []

        should_use_rag = use_rag if use_rag is not None else self.use_rag

        if should_use_rag and self.rag:
            try:
                context_str, sources = self.rag.get_context_for_query(
                    user_input,
                    top_k=top_k_sources
                )
                print(f"Retrieved {len(sources)} sources from vault")
            except Exception as e:
                print(f"RAG retrieval error: {e}")

        # Build LLM messages
        messages = self._build_messages(user_input, context_str)

        # Generate response
        print("Generating response...")
        response = self.llm.chat(
            user_message=user_input,
            system_prompt=self.system_prompt,
            conversation_history=messages
        )

        # Update Tri-Twin with reflection
        self.tri_twin.update_reflection({
            "sources_retrieved": len(sources),
            "glyph_state": glyph_state.glyph,
            "context_used": len(context_str) > 0
        })

        # Verify response with anti-hallucination layer
        verification = self.anti_hallucination.verify_response(
            response, sources, user_input
        )

        # Inject citations if needed
        if sources and verification["confidence"] < 0.7:
            response = self.anti_hallucination.inject_citations(response, sources)

        # Extract artifacts
        artifacts = self.artifact_gen.extract_artifacts(response)

        # Update Tri-Twin execution anchor
        self.tri_twin.update_execution(
            response=response,
            artifacts=[a.to_dict() for a in artifacts],
            sources=[{"file": s["file"], "title": s["title"]} for s in sources]
        )

        # Create continuity checkpoint
        self.continuity.checkpoint_interaction(
            user_input=user_input,
            assistant_response=response,
            metadata={
                "glyph": glyph_state.glyph,
                "sources_used": len(sources),
                "verification": verification
            }
        )

        # Compile response
        return {
            "response": response,
            "glyph": glyph_state.glyph,
            "glyph_meaning": glyph_state.meaning,
            "sources": sources,
            "artifacts": [a.to_dict() for a in artifacts],
            "verification": verification,
            "continuity_hash": self.continuity.current_hash,
            "tri_twin_state": state.to_dict()
        }

    def _build_messages(self, user_input: str, context: str) -> List[Dict]:
        """Build message list for LLM."""
        messages = self.tri_twin.get_conversation_context(last_n=5)

        # Inject context if available
        if context:
            context_message = f"[Context from vault]\n{context}\n\n[User question]\n{user_input}"
            messages.append({"role": "user", "content": context_message})
        else:
            messages.append({"role": "user", "content": user_input})

        return messages

    def chat(self, user_input: str) -> str:
        """
        Simple chat interface.

        Args:
            user_input: User's message

        Returns:
            Assistant's response
        """
        result = self.process_message(user_input)

        # Format response with glyph
        glyph_prefix = f"{result['glyph']} "

        return glyph_prefix + result["response"]

    def get_status(self) -> Dict:
        """Get chatbot status and diagnostics."""
        return {
            "llm_connected": self.llm.check_connection(),
            "rag_enabled": self.use_rag,
            "voice_enabled": self.use_voice,
            "conversation_turns": len(self.tri_twin.state_history),
            "continuity_checkpoints": len(self.continuity.checkpoints),
            "glyph_trail": self.glyph_engine.get_glyph_trail(last_n=10),
            "continuity_valid": self.continuity.verify_integrity()["valid"],
            "artifacts_generated": len(self.artifact_gen.artifacts)
        }

    def get_diagnostics(self) -> str:
        """Get formatted diagnostics string."""
        status = self.get_status()

        lines = [
            "═" * 60,
            "SOVEREIGN CHATBOT DIAGNOSTICS",
            "═" * 60,
            f"",
            f"Core Systems:",
            f"  LM Studio: {'✓ Connected' if status['llm_connected'] else '✗ Disconnected'}",
            f"  RAG System: {'✓ Enabled' if status['rag_enabled'] else '○ Disabled'}",
            f"  Voice I/O: {'✓ Enabled' if status['voice_enabled'] else '○ Disabled'}",
            f"",
            f"MirrorDNA Protocol:",
            f"  Conversation Turns: {status['conversation_turns']}",
            f"  Continuity: {'✓ Valid' if status['continuity_valid'] else '✗ Corrupted'}",
            f"  Checkpoints: {status['continuity_checkpoints']}",
            f"  Artifacts: {status['artifacts_generated']}",
            f"",
            f"Glyph Trail (recent): {' '.join(status['glyph_trail'])}",
            f"",
            "═" * 60,
        ]

        return "\n".join(lines)


# Factory function
def create_chatbot(
    vault_path: Optional[str] = None,
    use_rag: bool = True,
    use_voice: bool = False
) -> SovereignChatbot:
    """
    Create and initialize sovereign chatbot.

    Args:
        vault_path: Path to Obsidian vault
        use_rag: Enable RAG system
        use_voice: Enable voice I/O

    Returns:
        Initialized SovereignChatbot
    """
    # Use environment variable for vault path if not specified
    if vault_path is None:
        vault_path = os.getenv("OBSIDIAN_VAULT_PATH")

    return SovereignChatbot(
        vault_path=vault_path,
        use_rag=use_rag,
        use_voice=use_voice
    )
