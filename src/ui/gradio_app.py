"""
Gradio Web UI for Sovereign Chatbot
Threaded for no-lag performance
"""

import gradio as gr
import os
from typing import List, Tuple, Optional
import threading
from queue import Queue

from src.chatbot.sovereign_bot import create_chatbot


class GradioUI:
    """
    Gradio-based web interface for the sovereign chatbot.
    Uses threading to prevent UI lag during inference.
    """

    def __init__(self, vault_path: Optional[str] = None):
        """
        Initialize Gradio UI.

        Args:
            vault_path: Path to Obsidian vault
        """
        self.vault_path = vault_path or os.getenv("OBSIDIAN_VAULT_PATH", "./obsidian_vault")
        self.chatbot = None
        self.response_queue = Queue()

        # Initialize chatbot
        self._initialize_chatbot()

    def _initialize_chatbot(self):
        """Initialize the chatbot in a separate thread."""
        def init():
            try:
                self.chatbot = create_chatbot(
                    vault_path=self.vault_path if os.path.exists(self.vault_path) else None,
                    use_rag=os.path.exists(self.vault_path),
                    use_voice=False  # Disabled for web UI
                )
                print("Chatbot initialized successfully")
            except Exception as e:
                print(f"Chatbot initialization error: {e}")
                self.chatbot = None

        thread = threading.Thread(target=init)
        thread.start()
        thread.join(timeout=30)  # Wait up to 30s for initialization

    def chat_response(
        self,
        message: str,
        history: List[Tuple[str, str]]
    ) -> Tuple[str, List[Tuple[str, str]]]:
        """
        Generate chat response (called by Gradio).

        Args:
            message: User's message
            history: Chat history

        Returns:
            Tuple of (response, updated_history)
        """
        if not self.chatbot:
            return "Error: Chatbot not initialized. Please check LM Studio connection.", history

        try:
            # Process message in separate thread
            response_container = {"response": None, "error": None}

            def process():
                try:
                    result = self.chatbot.process_message(message)
                    response_container["response"] = result
                except Exception as e:
                    response_container["error"] = str(e)

            thread = threading.Thread(target=process)
            thread.start()
            thread.join(timeout=120)  # 2 minute timeout

            if response_container["error"]:
                response_text = f"Error: {response_container['error']}"
            elif response_container["response"]:
                result = response_container["response"]
                response_text = self._format_response(result)
            else:
                response_text = "Error: Response generation timed out."

            # Update history
            history.append((message, response_text))

            return "", history

        except Exception as e:
            error_msg = f"Error processing message: {str(e)}"
            history.append((message, error_msg))
            return "", history

    def _format_response(self, result: dict) -> str:
        """Format response with metadata."""
        parts = []

        # Glyph prefix
        glyph = result.get("glyph", "")
        glyph_meaning = result.get("glyph_meaning", "")
        parts.append(f"{glyph} *[{glyph_meaning}]*\n")

        # Main response
        parts.append(result["response"])

        # Sources if available
        sources = result.get("sources", [])
        if sources:
            parts.append("\n\n**Sources:**")
            for idx, source in enumerate(sources[:3], 1):
                title = source.get("title", "Unknown")
                similarity = source.get("similarity", 0.0)
                parts.append(f"{idx}. {title} (relevance: {similarity:.2f})")

        # Verification info
        verification = result.get("verification", {})
        if verification.get("hallucination_risk") in ["medium", "high"]:
            parts.append(f"\n\n*⚠️ {verification.get('recommendation', '')}*")

        return "\n".join(parts)

    def get_diagnostics(self) -> str:
        """Get chatbot diagnostics."""
        if not self.chatbot:
            return "Chatbot not initialized"

        return self.chatbot.get_diagnostics()

    def get_glyph_trail(self) -> str:
        """Get glyph trail visualization."""
        if not self.chatbot:
            return "No trail available"

        return self.chatbot.glyph_engine.get_trail_narrative(last_n=10)

    def get_continuity_status(self) -> str:
        """Get continuity trail status."""
        if not self.chatbot:
            return "No continuity data"

        return self.chatbot.continuity.get_trail_summary()

    def rebuild_rag_index(self) -> str:
        """Rebuild RAG index from vault."""
        if not self.chatbot or not self.chatbot.rag:
            return "RAG system not available"

        try:
            self.chatbot.rag.rebuild_index()
            return "✓ RAG index rebuilt successfully"
        except Exception as e:
            return f"Error rebuilding index: {e}"

    def create_interface(self) -> gr.Blocks:
        """Create and return Gradio interface."""
        with gr.Blocks(
            title="Sovereign Chatbot",
            theme=gr.themes.Soft()
        ) as interface:
            gr.Markdown("""
            # ◈ Sovereign Chatbot
            ### Offline AI Assistant with MirrorDNA Protocol
            *Aligned with Master Citation v15.2*
            """)

            with gr.Tabs():
                # Chat tab
                with gr.Tab("Chat"):
                    chatbot_ui = gr.Chatbot(
                        label="Conversation",
                        height=500,
                        show_label=True
                    )

                    with gr.Row():
                        msg_input = gr.Textbox(
                            label="Message",
                            placeholder="Enter your message...",
                            lines=2,
                            scale=4
                        )
                        send_btn = gr.Button("Send", scale=1, variant="primary")

                    gr.Markdown("*Response includes glyph symbolism and source citations*")

                    # Wire up chat
                    msg_input.submit(
                        self.chat_response,
                        inputs=[msg_input, chatbot_ui],
                        outputs=[msg_input, chatbot_ui]
                    )
                    send_btn.click(
                        self.chat_response,
                        inputs=[msg_input, chatbot_ui],
                        outputs=[msg_input, chatbot_ui]
                    )

                # Diagnostics tab
                with gr.Tab("Diagnostics"):
                    gr.Markdown("### System Status")

                    diagnostics_output = gr.Textbox(
                        label="Diagnostics",
                        lines=15,
                        interactive=False
                    )

                    refresh_diag_btn = gr.Button("Refresh Diagnostics")
                    refresh_diag_btn.click(
                        self.get_diagnostics,
                        outputs=diagnostics_output
                    )

                    # Auto-load on tab open
                    interface.load(
                        self.get_diagnostics,
                        outputs=diagnostics_output
                    )

                # Glyph Trail tab
                with gr.Tab("Glyph Trail"):
                    gr.Markdown("### Symbolic Continuity Trail")

                    glyph_output = gr.Textbox(
                        label="Glyph Trail Narrative",
                        lines=15,
                        interactive=False
                    )

                    refresh_glyph_btn = gr.Button("Refresh Trail")
                    refresh_glyph_btn.click(
                        self.get_glyph_trail,
                        outputs=glyph_output
                    )

                # Continuity tab
                with gr.Tab("Continuity"):
                    gr.Markdown("### Conversation Continuity Tracking")

                    continuity_output = gr.Textbox(
                        label="Continuity Trail",
                        lines=15,
                        interactive=False
                    )

                    refresh_cont_btn = gr.Button("Refresh Continuity")
                    refresh_cont_btn.click(
                        self.get_continuity_status,
                        outputs=continuity_output
                    )

                # RAG Management tab
                with gr.Tab("RAG Management"):
                    gr.Markdown(f"""
                    ### Obsidian Vault Integration
                    **Vault Path:** `{self.vault_path}`
                    """)

                    rebuild_output = gr.Textbox(
                        label="Rebuild Status",
                        lines=3,
                        interactive=False
                    )

                    rebuild_btn = gr.Button("Rebuild RAG Index", variant="secondary")
                    rebuild_btn.click(
                        self.rebuild_rag_index,
                        outputs=rebuild_output
                    )

                    gr.Markdown("""
                    **Note:** Rebuilding the index will re-scan all markdown files in your vault
                    and regenerate the FAISS embeddings. This may take a few minutes.
                    """)

            # Footer
            gr.Markdown("""
            ---
            **Protocol:** Master Citation v15.2 | **Mode:** Offline-Sovereign | **Engine:** Llama 3.1 8B via LM Studio
            """)

        return interface

    def launch(
        self,
        server_name: str = "127.0.0.1",
        server_port: int = 7860,
        share: bool = False
    ):
        """
        Launch the Gradio interface.

        Args:
            server_name: Host to bind to
            server_port: Port to bind to
            share: Create public share link (not recommended for sovereign mode)
        """
        interface = self.create_interface()

        print(f"\n{'='*60}")
        print("Launching Sovereign Chatbot Web UI")
        print(f"{'='*60}")
        print(f"Local URL: http://{server_name}:{server_port}")
        print(f"Vault Path: {self.vault_path}")
        print(f"{'='*60}\n")

        interface.launch(
            server_name=server_name,
            server_port=server_port,
            share=share,
            show_error=True
        )


def launch_ui(vault_path: Optional[str] = None, port: int = 7860):
    """
    Launch the Gradio UI.

    Args:
        vault_path: Path to Obsidian vault
        port: Port to run on
    """
    ui = GradioUI(vault_path=vault_path)
    ui.launch(server_port=port)
