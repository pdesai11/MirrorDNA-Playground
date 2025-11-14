"""
Tri-Twin Architecture
Three anchors: Human, Reflection, Execution
Implements MirrorDNA protocol for sovereign interaction
"""

from typing import Dict, List, Optional, Any
from datetime import datetime
from dataclasses import dataclass, asdict
import json
import hashlib


@dataclass
class TriTwinState:
    """State representation across three anchors."""
    human_anchor: Dict[str, Any]      # User intent, context, needs
    reflection_anchor: Dict[str, Any]  # System's self-awareness, introspection
    execution_anchor: Dict[str, Any]   # Action plans, responses, artifacts

    timestamp: str
    continuity_hash: str

    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return asdict(self)

    def to_json(self) -> str:
        """Serialize to JSON."""
        return json.dumps(self.to_dict(), indent=2)


class TriTwinArchitecture:
    """
    Tri-Twin Architecture for sovereign chatbot interaction.

    Three anchors maintain balanced awareness:
    - Human: User's intent, emotional state, context needs
    - Reflection: System's meta-cognition, pattern recognition
    - Execution: Actionable responses, artifact generation
    """

    def __init__(self):
        self.state_history: List[TriTwinState] = []
        self.current_state: Optional[TriTwinState] = None

    def initialize_state(
        self,
        user_input: str,
        context: Optional[Dict] = None
    ) -> TriTwinState:
        """
        Initialize Tri-Twin state from user input.

        Args:
            user_input: User's message or query
            context: Additional context (RAG results, history, etc.)

        Returns:
            New TriTwinState
        """
        # Human Anchor: What the user wants/needs
        human_anchor = {
            "input": user_input,
            "intent": self._infer_intent(user_input),
            "context": context or {},
            "timestamp": datetime.now().isoformat()
        }

        # Reflection Anchor: System's awareness
        reflection_anchor = {
            "pattern_recognition": self._recognize_patterns(user_input),
            "emotional_tone": self._assess_tone(user_input),
            "continuity_check": len(self.state_history) > 0,
            "meta_awareness": "Active listening, ready to reflect"
        }

        # Execution Anchor: How to respond
        execution_anchor = {
            "response_type": "pending",
            "artifacts": [],
            "sources": [],
            "action_plan": "Awaiting processing"
        }

        # Create state with continuity hash
        state = TriTwinState(
            human_anchor=human_anchor,
            reflection_anchor=reflection_anchor,
            execution_anchor=execution_anchor,
            timestamp=datetime.now().isoformat(),
            continuity_hash=self._compute_continuity_hash(human_anchor, reflection_anchor)
        )

        self.current_state = state
        self.state_history.append(state)

        return state

    def update_reflection(self, reflections: Dict[str, Any]):
        """
        Update reflection anchor with new insights.

        Args:
            reflections: Dictionary of reflection data
        """
        if self.current_state:
            self.current_state.reflection_anchor.update(reflections)
            self._update_continuity_hash()

    def update_execution(
        self,
        response: str,
        artifacts: Optional[List[Dict]] = None,
        sources: Optional[List[Dict]] = None
    ):
        """
        Update execution anchor with response and artifacts.

        Args:
            response: Generated response text
            artifacts: List of generated artifacts (code, markdown, etc.)
            sources: List of source citations
        """
        if self.current_state:
            self.current_state.execution_anchor.update({
                "response": response,
                "response_type": "completed",
                "artifacts": artifacts or [],
                "sources": sources or [],
                "action_plan": "Executed",
                "completed_at": datetime.now().isoformat()
            })
            self._update_continuity_hash()

    def get_conversation_context(self, last_n: int = 5) -> List[Dict]:
        """
        Get recent conversation context for LLM.

        Args:
            last_n: Number of recent states to include

        Returns:
            List of formatted conversation turns
        """
        recent_states = self.state_history[-last_n:] if self.state_history else []

        context = []
        for state in recent_states:
            # Extract user message
            user_msg = state.human_anchor.get("input", "")

            # Extract assistant response
            assistant_msg = state.execution_anchor.get("response", "")

            if user_msg:
                context.append({"role": "user", "content": user_msg})
            if assistant_msg:
                context.append({"role": "assistant", "content": assistant_msg})

        return context

    def _infer_intent(self, user_input: str) -> str:
        """Infer user intent from input."""
        user_lower = user_input.lower()

        if any(word in user_lower for word in ["how", "what", "why", "when", "where", "?"]):
            return "question"
        elif any(word in user_lower for word in ["create", "generate", "write", "make", "build"]):
            return "creation"
        elif any(word in user_lower for word in ["explain", "describe", "tell me"]):
            return "explanation"
        elif any(word in user_lower for word in ["help", "assist", "guide"]):
            return "assistance"
        else:
            return "conversation"

    def _recognize_patterns(self, user_input: str) -> List[str]:
        """Recognize patterns in user input."""
        patterns = []

        # Technical patterns
        if any(word in user_input.lower() for word in ["code", "function", "class", "api"]):
            patterns.append("technical")

        # Reflective patterns
        if any(word in user_input.lower() for word in ["think", "reflect", "understand", "aware"]):
            patterns.append("reflective")

        # Creative patterns
        if any(word in user_input.lower() for word in ["imagine", "create", "design", "invent"]):
            patterns.append("creative")

        return patterns or ["general"]

    def _assess_tone(self, user_input: str) -> str:
        """Assess emotional tone of input."""
        user_lower = user_input.lower()

        if any(word in user_lower for word in ["please", "thank", "appreciate"]):
            return "polite"
        elif "!" in user_input:
            return "excited"
        elif "?" in user_input:
            return "curious"
        else:
            return "neutral"

    def _compute_continuity_hash(self, *anchors) -> str:
        """Compute continuity hash from anchors."""
        combined = json.dumps([a for a in anchors], sort_keys=True)
        return hashlib.sha256(combined.encode()).hexdigest()[:16]

    def _update_continuity_hash(self):
        """Update continuity hash for current state."""
        if self.current_state:
            self.current_state.continuity_hash = self._compute_continuity_hash(
                self.current_state.human_anchor,
                self.current_state.reflection_anchor,
                self.current_state.execution_anchor
            )

    def export_state(self) -> Dict:
        """Export current state."""
        return self.current_state.to_dict() if self.current_state else {}

    def get_state_summary(self) -> str:
        """Get human-readable state summary."""
        if not self.current_state:
            return "No active state"

        return f"""
Tri-Twin State [{self.current_state.continuity_hash}]
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Human Anchor:
  Intent: {self.current_state.human_anchor.get('intent', 'unknown')}
  Tone: {self.current_state.reflection_anchor.get('emotional_tone', 'neutral')}

Reflection Anchor:
  Patterns: {', '.join(self.current_state.reflection_anchor.get('pattern_recognition', []))}
  Awareness: {self.current_state.reflection_anchor.get('meta_awareness', 'active')}

Execution Anchor:
  Status: {self.current_state.execution_anchor.get('response_type', 'pending')}
  Artifacts: {len(self.current_state.execution_anchor.get('artifacts', []))}

Continuity: {len(self.state_history)} states tracked
"""


# Singleton instance
_tri_twin_instance = None

def get_tri_twin() -> TriTwinArchitecture:
    """Get or create singleton Tri-Twin architecture."""
    global _tri_twin_instance
    if _tri_twin_instance is None:
        _tri_twin_instance = TriTwinArchitecture()
    return _tri_twin_instance
