#!/usr/bin/env python3
"""
Sovereign Chatbot - Main Entry Point
MirrorDNA Playground Prototype
"""

import os
import sys
import argparse
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent))

from src.ui.gradio_app import launch_ui
from src.chatbot.sovereign_bot import create_chatbot


def main():
    """Main entry point."""
    parser = argparse.ArgumentParser(
        description="Sovereign Chatbot - Offline AI Assistant with MirrorDNA Protocol",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py                                    # Launch web UI
  python main.py --vault ~/Documents/ObsidianVault  # Use specific vault
  python main.py --cli                              # CLI mode instead of web UI
  python main.py --port 8080                        # Use custom port

Requirements:
  - LM Studio running on localhost:1234 with Llama 3.1 8B loaded
  - (Optional) Obsidian vault path for RAG features
        """
    )

    parser.add_argument(
        "--vault",
        type=str,
        default=os.getenv("OBSIDIAN_VAULT_PATH", "./obsidian_vault"),
        help="Path to Obsidian vault directory (default: ./obsidian_vault)"
    )

    parser.add_argument(
        "--port",
        type=int,
        default=7860,
        help="Port for web UI (default: 7860)"
    )

    parser.add_argument(
        "--cli",
        action="store_true",
        help="Run in CLI mode instead of web UI"
    )

    parser.add_argument(
        "--no-rag",
        action="store_true",
        help="Disable RAG system"
    )

    args = parser.parse_args()

    # Display banner
    print_banner()

    # Check vault path
    vault_exists = os.path.exists(args.vault)
    if not vault_exists and not args.no_rag:
        print(f"⚠️  Warning: Vault path not found: {args.vault}")
        print("   RAG features will be disabled.")
        print("   Set OBSIDIAN_VAULT_PATH environment variable or use --vault flag")
        print()

    # Launch appropriate mode
    if args.cli:
        run_cli(args.vault if vault_exists else None, not args.no_rag)
    else:
        launch_ui(
            vault_path=args.vault if vault_exists else None,
            port=args.port
        )


def print_banner():
    """Print startup banner."""
    banner = """
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              ◈ SOVEREIGN CHATBOT ◈                       ║
║                                                           ║
║         Offline AI Assistant with MirrorDNA              ║
║         Protocol: Master Citation v15.2                  ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """
    print(banner)


def run_cli(vault_path, use_rag):
    """Run chatbot in CLI mode."""
    print("Initializing CLI mode...\n")

    # Create chatbot
    bot = create_chatbot(
        vault_path=vault_path,
        use_rag=use_rag,
        use_voice=False
    )

    print("\n" + bot.get_diagnostics() + "\n")
    print("Type 'quit' or 'exit' to end the session")
    print("Type '/diagnostics' for system status")
    print("Type '/glyph' for glyph trail")
    print("Type '/continuity' for continuity status")
    print("─" * 60 + "\n")

    # Chat loop
    while True:
        try:
            user_input = input("You: ").strip()

            if not user_input:
                continue

            if user_input.lower() in ["quit", "exit"]:
                print("\n◈ Session ending. May your path be clear.")
                break

            if user_input == "/diagnostics":
                print("\n" + bot.get_diagnostics() + "\n")
                continue

            if user_input == "/glyph":
                print("\n" + bot.glyph_engine.get_trail_narrative() + "\n")
                continue

            if user_input == "/continuity":
                print("\n" + bot.continuity.get_trail_summary() + "\n")
                continue

            # Process message
            result = bot.process_message(user_input)

            # Display response
            print(f"\n{result['glyph']} [{result['glyph_meaning']}]")
            print(f"Assistant: {result['response']}\n")

            # Display sources if available
            if result.get("sources"):
                print("Sources:")
                for idx, source in enumerate(result["sources"][:3], 1):
                    print(f"  {idx}. {source['title']} (relevance: {source['similarity']:.2f})")
                print()

        except KeyboardInterrupt:
            print("\n\n◈ Session interrupted. May your path be clear.")
            break
        except Exception as e:
            print(f"\nError: {e}\n")


if __name__ == "__main__":
    main()
