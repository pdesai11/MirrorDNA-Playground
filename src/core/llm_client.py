"""
LM Studio API Client for Llama 3.1 8B
Offline-sovereign LLM integration
"""

import os
import requests
from typing import Optional, Dict, Any, List
import json


class LMStudioClient:
    """
    Client for LM Studio local API server.
    Expects LM Studio running on localhost:1234 with Llama 3.1 8B loaded.
    """

    def __init__(
        self,
        base_url: str = "http://localhost:1234/v1",
        model: str = "llama-3.1-8b",
        temperature: float = 0.7,
        max_tokens: int = 2048
    ):
        self.base_url = base_url
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.chat_endpoint = f"{base_url}/chat/completions"

    def check_connection(self) -> bool:
        """Verify LM Studio server is running and accessible."""
        try:
            response = requests.get(f"{self.base_url}/models", timeout=5)
            return response.status_code == 200
        except requests.exceptions.RequestException:
            return False

    def generate_response(
        self,
        messages: List[Dict[str, str]],
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        stream: bool = False
    ) -> Dict[str, Any]:
        """
        Generate response from LM Studio.

        Args:
            messages: List of message dicts with 'role' and 'content'
            temperature: Override default temperature
            max_tokens: Override default max tokens
            stream: Enable streaming (not fully supported yet)

        Returns:
            Response dict with generated text
        """
        payload = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature or self.temperature,
            "max_tokens": max_tokens or self.max_tokens,
            "stream": stream
        }

        try:
            response = requests.post(
                self.chat_endpoint,
                json=payload,
                timeout=120  # Generous timeout for local inference
            )
            response.raise_for_status()

            result = response.json()
            return {
                "success": True,
                "content": result["choices"][0]["message"]["content"],
                "usage": result.get("usage", {}),
                "model": result.get("model", self.model)
            }

        except requests.exceptions.RequestException as e:
            return {
                "success": False,
                "error": str(e),
                "content": None
            }

    def chat(
        self,
        user_message: str,
        system_prompt: Optional[str] = None,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> str:
        """
        Simple chat interface.

        Args:
            user_message: User's input message
            system_prompt: Optional system prompt
            conversation_history: Optional previous messages

        Returns:
            Assistant's response text
        """
        messages = []

        # Add system prompt if provided
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})

        # Add conversation history if provided
        if conversation_history:
            messages.extend(conversation_history)

        # Add current user message
        messages.append({"role": "user", "content": user_message})

        # Generate response
        result = self.generate_response(messages)

        if result["success"]:
            return result["content"]
        else:
            return f"Error: {result.get('error', 'Unknown error occurred')}"


# Singleton instance
_client_instance = None

def get_llm_client(force_mock: bool = False):
    """
    Get or create singleton LM Studio client.

    Args:
        force_mock: Force mock mode regardless of environment

    Returns:
        LMStudioClient or MockLMStudioClient instance

    Environment Variables:
        LM_STUDIO_MOCK_MODE: Set to 'true' to use mock client
        LM_STUDIO_URL: Override default LM Studio URL
        LM_STUDIO_MODEL: Override default model name
    """
    global _client_instance

    if _client_instance is None:
        # Check if mock mode is enabled
        mock_mode = force_mock or os.getenv('LM_STUDIO_MOCK_MODE', 'false').lower() == 'true'

        if mock_mode:
            from src.core.mock_llm_client import create_mock_client
            _client_instance = create_mock_client(
                base_url=os.getenv('LM_STUDIO_URL', 'http://localhost:1234/v1'),
                model=os.getenv('LM_STUDIO_MODEL', 'mock-llama-3.1-8b')
            )
            print("🔧 Mock mode enabled - using mock LLM client")
        else:
            # Try to connect to LM Studio
            client = LMStudioClient(
                base_url=os.getenv('LM_STUDIO_URL', 'http://localhost:1234/v1'),
                model=os.getenv('LM_STUDIO_MODEL', 'llama-3.1-8b')
            )

            if not client.check_connection():
                print("⚠️  Warning: Cannot connect to LM Studio")
                print("   Falling back to mock mode")
                print("   Start LM Studio or set LM_STUDIO_MOCK_MODE=true")
                from src.core.mock_llm_client import create_mock_client
                _client_instance = create_mock_client()
            else:
                _client_instance = client
                print("✓ Connected to LM Studio")

    return _client_instance
