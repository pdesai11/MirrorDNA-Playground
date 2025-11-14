"""
Artifact Generation System
Extracts and formats code blocks, markdown, and structured content
"""

import re
from typing import List, Dict, Optional
from dataclasses import dataclass
from datetime import datetime
import hashlib


@dataclass
class Artifact:
    """Represents a generated artifact (code, markdown, etc.)"""
    type: str  # 'code', 'markdown', 'json', 'text'
    content: str
    language: Optional[str]  # For code artifacts
    title: Optional[str]
    timestamp: str
    artifact_id: str
    metadata: Dict

    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return {
            "type": self.type,
            "content": self.content,
            "language": self.language,
            "title": self.title,
            "timestamp": self.timestamp,
            "artifact_id": self.artifact_id,
            "metadata": self.metadata
        }


class ArtifactGenerator:
    """
    Generates and extracts artifacts from LLM responses.
    """

    def __init__(self):
        self.artifacts: List[Artifact] = []

        # Patterns for extracting code blocks
        self.code_block_pattern = re.compile(
            r'```(\w+)?\n(.*?)```',
            re.DOTALL
        )

    def extract_artifacts(self, text: str, context: Optional[Dict] = None) -> List[Artifact]:
        """
        Extract all artifacts from text.

        Args:
            text: Response text to extract from
            context: Optional context metadata

        Returns:
            List of extracted artifacts
        """
        artifacts = []

        # Extract code blocks
        for match in self.code_block_pattern.finditer(text):
            language = match.group(1) or "text"
            content = match.group(2).strip()

            artifact = self._create_artifact(
                type="code",
                content=content,
                language=language,
                context=context
            )
            artifacts.append(artifact)

        # Extract JSON blocks (if any)
        json_blocks = re.findall(r'\{[\s\S]*?\}', text)
        for json_block in json_blocks:
            if len(json_block) > 50:  # Minimum size for meaningful JSON
                artifact = self._create_artifact(
                    type="json",
                    content=json_block,
                    context=context
                )
                artifacts.append(artifact)

        # Store artifacts
        self.artifacts.extend(artifacts)

        return artifacts

    def _create_artifact(
        self,
        type: str,
        content: str,
        language: Optional[str] = None,
        title: Optional[str] = None,
        context: Optional[Dict] = None
    ) -> Artifact:
        """Create an artifact with metadata."""
        timestamp = datetime.now().isoformat()

        # Generate artifact ID
        artifact_id = hashlib.md5(
            f"{timestamp}{content}".encode()
        ).hexdigest()[:12]

        # Infer title if not provided
        if not title:
            if type == "code" and language:
                title = f"{language.capitalize()} Code"
            else:
                title = f"{type.capitalize()} Artifact"

        return Artifact(
            type=type,
            content=content,
            language=language,
            title=title,
            timestamp=timestamp,
            artifact_id=artifact_id,
            metadata=context or {}
        )

    def generate_markdown_artifact(
        self,
        content: str,
        title: str,
        metadata: Optional[Dict] = None
    ) -> Artifact:
        """
        Generate a markdown artifact.

        Args:
            content: Markdown content
            title: Artifact title
            metadata: Optional metadata

        Returns:
            Markdown artifact
        """
        artifact = self._create_artifact(
            type="markdown",
            content=content,
            title=title,
            context=metadata
        )

        self.artifacts.append(artifact)
        return artifact

    def generate_code_artifact(
        self,
        code: str,
        language: str,
        title: Optional[str] = None,
        metadata: Optional[Dict] = None
    ) -> Artifact:
        """
        Generate a code artifact.

        Args:
            code: Source code
            language: Programming language
            title: Optional title
            metadata: Optional metadata

        Returns:
            Code artifact
        """
        artifact = self._create_artifact(
            type="code",
            content=code,
            language=language,
            title=title,
            context=metadata
        )

        self.artifacts.append(artifact)
        return artifact

    def format_artifact(self, artifact: Artifact) -> str:
        """
        Format artifact for display.

        Args:
            artifact: Artifact to format

        Returns:
            Formatted string
        """
        lines = []
        lines.append(f"📦 Artifact: {artifact.title}")
        lines.append(f"ID: {artifact.artifact_id}")
        lines.append(f"Type: {artifact.type}")

        if artifact.language:
            lines.append(f"Language: {artifact.language}")

        lines.append(f"Generated: {artifact.timestamp}")
        lines.append("-" * 50)

        if artifact.type == "code" and artifact.language:
            lines.append(f"```{artifact.language}")
            lines.append(artifact.content)
            lines.append("```")
        else:
            lines.append(artifact.content)

        return "\n".join(lines)

    def get_recent_artifacts(self, count: int = 5) -> List[Artifact]:
        """Get most recent artifacts."""
        return self.artifacts[-count:] if self.artifacts else []

    def export_artifacts(self) -> List[Dict]:
        """Export all artifacts as dictionaries."""
        return [artifact.to_dict() for artifact in self.artifacts]


# Singleton instance
_artifact_generator_instance = None

def get_artifact_generator() -> ArtifactGenerator:
    """Get or create singleton artifact generator."""
    global _artifact_generator_instance
    if _artifact_generator_instance is None:
        _artifact_generator_instance = ArtifactGenerator()
    return _artifact_generator_instance
