"""
Anti-Hallucination Layer
Source citation and fact-checking against vault
"""

from typing import List, Dict, Tuple, Optional
import re


class AntiHallucinationLayer:
    """
    Verifies LLM responses against source documents.
    Enforces citation and fact-checking.
    """

    def __init__(self):
        self.citation_pattern = re.compile(r'\[Source: ([^\]]+)\]')

    def verify_response(
        self,
        response: str,
        sources: List[Dict],
        user_query: str
    ) -> Dict:
        """
        Verify response against sources.

        Args:
            response: LLM generated response
            sources: List of source documents used
            user_query: Original user query

        Returns:
            Verification report
        """
        # Extract citations from response
        citations = self.citation_pattern.findall(response)

        # Check if response uses provided sources
        uses_sources = len(citations) > 0 or any(
            self._response_references_source(response, source)
            for source in sources
        )

        # Calculate confidence based on source usage
        confidence = self._calculate_confidence(response, sources)

        # Detect potential hallucination markers
        hallucination_risk = self._assess_hallucination_risk(response, sources)

        return {
            "verified": uses_sources,
            "citations_found": len(citations),
            "citations": citations,
            "sources_used": len(sources),
            "confidence": confidence,
            "hallucination_risk": hallucination_risk,
            "recommendation": self._get_recommendation(confidence, hallucination_risk)
        }

    def _response_references_source(self, response: str, source: Dict) -> bool:
        """Check if response references a source."""
        source_title = source.get("title", "")
        source_file = source.get("file", "")

        response_lower = response.lower()

        # Check for title or filename mentions
        return (
            source_title.lower() in response_lower or
            source_file.lower() in response_lower
        )

    def _calculate_confidence(self, response: str, sources: List[Dict]) -> float:
        """
        Calculate confidence score for response.

        Based on:
        - Number of sources
        - Citation presence
        - Hedging language
        """
        confidence = 0.5  # Base confidence

        # Boost for source usage
        if sources:
            confidence += 0.2 * min(len(sources) / 3, 1.0)

        # Boost for citations
        citations = self.citation_pattern.findall(response)
        if citations:
            confidence += 0.2

        # Reduce for hedging language (uncertainty markers)
        hedging_words = [
            "might", "maybe", "possibly", "perhaps", "could be",
            "i think", "i believe", "probably", "likely"
        ]
        response_lower = response.lower()
        hedging_count = sum(1 for word in hedging_words if word in response_lower)

        if hedging_count > 2:
            confidence -= 0.2

        # Clamp to [0, 1]
        return max(0.0, min(1.0, confidence))

    def _assess_hallucination_risk(self, response: str, sources: List[Dict]) -> str:
        """
        Assess risk of hallucination.

        Returns:
            'low', 'medium', or 'high'
        """
        # High risk if no sources provided
        if not sources:
            return "high"

        # Check for specific claims without citations
        specific_markers = [
            r'\d{4}',  # Years
            r'\d+%',   # Percentages
            r'\d+ (people|users|individuals)',  # Specific counts
            r'according to',
            r'research shows',
            r'studies indicate'
        ]

        response_lower = response.lower()
        citations = self.citation_pattern.findall(response)

        specific_claims = sum(
            1 for pattern in specific_markers
            if re.search(pattern, response_lower)
        )

        # High risk if many specific claims but no citations
        if specific_claims > 2 and len(citations) == 0:
            return "high"

        # Medium risk if some specific claims
        if specific_claims > 0 and len(citations) < specific_claims:
            return "medium"

        return "low"

    def _get_recommendation(self, confidence: float, risk: str) -> str:
        """Get recommendation based on verification."""
        if risk == "high" or confidence < 0.4:
            return "High risk: Response should be verified against sources"
        elif risk == "medium" or confidence < 0.6:
            return "Medium risk: Response may need additional verification"
        else:
            return "Low risk: Response appears well-grounded in sources"

    def format_citations(self, sources: List[Dict]) -> str:
        """
        Format sources as citations.

        Args:
            sources: List of source documents

        Returns:
            Formatted citation string
        """
        if not sources:
            return ""

        citation_lines = ["\n\n**Sources:**"]

        for idx, source in enumerate(sources, 1):
            title = source.get("title", "Unknown")
            file = source.get("file", "")
            similarity = source.get("similarity", 0.0)

            citation_lines.append(
                f"{idx}. {title} (relevance: {similarity:.2f})"
            )

        return "\n".join(citation_lines)

    def inject_citations(self, response: str, sources: List[Dict]) -> str:
        """
        Inject citation references into response if missing.

        Args:
            response: Original response
            sources: Source documents

        Returns:
            Response with citations
        """
        # If response already has citations, leave it
        if self.citation_pattern.search(response):
            return response

        # Otherwise, append source list
        citations = self.format_citations(sources)
        return response + citations


# Singleton instance
_anti_hallucination_instance = None

def get_anti_hallucination_layer() -> AntiHallucinationLayer:
    """Get or create singleton anti-hallucination layer."""
    global _anti_hallucination_instance
    if _anti_hallucination_instance is None:
        _anti_hallucination_instance = AntiHallucinationLayer()
    return _anti_hallucination_instance
