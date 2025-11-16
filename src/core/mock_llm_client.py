"""
Mock LLM Client for Development and Testing
Allows running the app without LM Studio
"""

import time
import random
from typing import Optional, Dict, Any, List


class MockLMStudioClient:
    """
    Mock LM Studio client for development and testing.
    Returns realistic mock responses without requiring LM Studio.
    """

    def __init__(
        self,
        base_url: str = "http://localhost:1234/v1",
        model: str = "mock-llama-3.1-8b",
        temperature: float = 0.7,
        max_tokens: int = 2048,
        response_delay: float = 1.5  # Simulate realistic inference time
    ):
        self.base_url = base_url
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens
        self.response_delay = response_delay
        self.call_count = 0

    def check_connection(self) -> bool:
        """Mock connection check - always returns True."""
        return True

    def _generate_mock_response(self, user_message: str, system_prompt: Optional[str] = None) -> str:
        """Generate a realistic mock response based on the user message."""

        # Simulate inference delay
        delay = self.response_delay + random.uniform(-0.3, 0.3)
        time.sleep(max(0.1, delay))

        # Simple pattern matching for common queries
        message_lower = user_message.lower()

        # Greetings
        if any(word in message_lower for word in ['hello', 'hi', 'hey', 'greetings']):
            responses = [
                "Hello! I'm running in mock mode. How can I assist you today?",
                "Greetings! This is a mock response. What would you like to explore?",
                "Hi there! I'm a mock assistant ready to help.",
            ]
            return random.choice(responses)

        # Questions about MirrorDNA
        if 'mirrordna' in message_lower or 'protocol' in message_lower:
            return """MirrorDNA is a protocol for maintaining continuity and symbolic awareness in AI systems. The core principles include:

1. **Tri-Twin Architecture**: Balancing Human, Reflection, and Execution anchors
2. **Symbolic Continuity**: Using glyphs to track conversational evolution
3. **Zero-Drift Enforcement**: Cryptographic checksums for integrity

This response is generated in mock mode for testing purposes."""

        # Code requests
        if 'code' in message_lower or 'function' in message_lower or 'write' in message_lower:
            return """Here's a mock code example:

```python
def mock_function(param):
    \"\"\"This is a mock function for testing.\"\"\"
    return f"Processed: {param}"
```

Note: This is a mock response generated for development/testing."""

        # Questions about setup or configuration
        if any(word in message_lower for word in ['setup', 'install', 'configure', 'how to']):
            return """For setup instructions, please refer to:
- README.md for quick start
- docs/SETUP.md for detailed installation
- docs/INSTALL_CROSSPLATFORM.md for platform-specific guides

This is a mock response. In production, I would provide more contextual guidance based on your specific question."""

        # Meta questions about being in mock mode
        if 'mock' in message_lower or 'test' in message_lower:
            return f"""Yes, I'm running in mock mode! This allows development and testing without LM Studio.

**Mock Mode Info:**
- Call count: {self.call_count + 1}
- Simulated delay: ~{self.response_delay}s
- Model: {self.model}

To use the real LLM, start LM Studio and disable mock mode."""

        # Default response for anything else
        return f"""I understand you said: "{user_message[:100]}{'...' if len(user_message) > 100 else ''}"

This is a mock response generated for testing. In production mode with LM Studio running, I would provide a more contextual and helpful response based on your Obsidian vault and the MirrorDNA protocol.

**Mock Mode Active** - Set LM_STUDIO_MOCK_MODE=false to use real LLM."""

    def generate_response(
        self,
        messages: List[Dict[str, str]],
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        stream: bool = False
    ) -> Dict[str, Any]:
        """
        Generate mock response.

        Args:
            messages: List of message dicts with 'role' and 'content'
            temperature: Override default temperature (ignored in mock)
            max_tokens: Override default max tokens (ignored in mock)
            stream: Enable streaming (ignored in mock)

        Returns:
            Response dict with generated text
        """
        self.call_count += 1

        # Extract user message and system prompt from messages
        user_message = ""
        system_prompt = None

        for msg in messages:
            if msg["role"] == "system":
                system_prompt = msg["content"]
            elif msg["role"] == "user":
                user_message = msg["content"]

        # Generate mock response
        content = self._generate_mock_response(user_message, system_prompt)

        # Calculate mock token usage
        tokens_used = len(content.split()) + len(user_message.split())

        return {
            "success": True,
            "content": content,
            "usage": {
                "prompt_tokens": len(user_message.split()),
                "completion_tokens": len(content.split()),
                "total_tokens": tokens_used
            },
            "model": self.model,
            "mock_mode": True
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
            return f"Mock Error: {result.get('error', 'Unknown error occurred')}"


def create_mock_client(**kwargs) -> MockLMStudioClient:
    """Create a new mock LLM client instance."""
    return MockLMStudioClient(**kwargs)
