"""
Continuity Checksum System
Hash trails for tracking conversation integrity
Master Citation v15.2 compliant
"""

from typing import List, Dict, Optional
from dataclasses import dataclass, asdict
from datetime import datetime
import hashlib
import json


@dataclass
class ContinuityCheckpoint:
    """A checkpoint in the continuity trail."""
    checkpoint_id: str
    timestamp: str
    session_id: str
    data_hash: str
    previous_hash: Optional[str]
    metadata: Dict

    def to_dict(self) -> Dict:
        """Convert to dictionary."""
        return asdict(self)


class ContinuityTracker:
    """
    Tracks conversation continuity via hash trails.

    Each interaction creates a checkpoint with:
    - Content hash
    - Link to previous checkpoint
    - Metadata about the interaction

    Creates an immutable audit trail of the conversation.
    """

    def __init__(self, session_id: Optional[str] = None):
        """
        Initialize continuity tracker.

        Args:
            session_id: Optional session identifier
        """
        self.session_id = session_id or self._generate_session_id()
        self.checkpoints: List[ContinuityCheckpoint] = []
        self.current_hash: Optional[str] = None

        # Initialize genesis checkpoint
        self._create_genesis_checkpoint()

    def _generate_session_id(self) -> str:
        """Generate unique session ID."""
        timestamp = datetime.now().isoformat()
        return hashlib.sha256(timestamp.encode()).hexdigest()[:16]

    def _create_genesis_checkpoint(self):
        """Create the genesis checkpoint."""
        genesis = ContinuityCheckpoint(
            checkpoint_id="genesis",
            timestamp=datetime.now().isoformat(),
            session_id=self.session_id,
            data_hash=hashlib.sha256(b"genesis").hexdigest()[:16],
            previous_hash=None,
            metadata={"type": "genesis", "protocol": "Master Citation v15.2"}
        )

        self.checkpoints.append(genesis)
        self.current_hash = genesis.data_hash

    def create_checkpoint(
        self,
        data: Dict,
        checkpoint_type: str = "interaction"
    ) -> ContinuityCheckpoint:
        """
        Create new checkpoint in the continuity trail.

        Args:
            data: Data to checkpoint (user input, response, etc.)
            checkpoint_type: Type of checkpoint

        Returns:
            New checkpoint
        """
        # Serialize data for hashing
        data_json = json.dumps(data, sort_keys=True)
        data_hash = hashlib.sha256(data_json.encode()).hexdigest()[:16]

        # Create checkpoint
        checkpoint = ContinuityCheckpoint(
            checkpoint_id=f"cp_{len(self.checkpoints)}",
            timestamp=datetime.now().isoformat(),
            session_id=self.session_id,
            data_hash=data_hash,
            previous_hash=self.current_hash,
            metadata={
                "type": checkpoint_type,
                "checkpoint_number": len(self.checkpoints),
                "data_preview": str(data)[:100]
            }
        )

        self.checkpoints.append(checkpoint)
        self.current_hash = data_hash

        return checkpoint

    def verify_integrity(self) -> Dict:
        """
        Verify integrity of the continuity trail.

        Returns:
            Verification report
        """
        if len(self.checkpoints) <= 1:
            return {
                "valid": True,
                "checkpoints": len(self.checkpoints),
                "breaks": []
            }

        breaks = []

        # Verify chain linkage
        for i in range(1, len(self.checkpoints)):
            current = self.checkpoints[i]
            previous = self.checkpoints[i - 1]

            if current.previous_hash != previous.data_hash:
                breaks.append({
                    "position": i,
                    "checkpoint_id": current.checkpoint_id,
                    "expected_previous": previous.data_hash,
                    "found_previous": current.previous_hash
                })

        return {
            "valid": len(breaks) == 0,
            "checkpoints": len(self.checkpoints),
            "breaks": breaks,
            "session_id": self.session_id,
            "current_hash": self.current_hash
        }

    def get_trail_summary(self) -> str:
        """
        Get human-readable trail summary.

        Returns:
            Formatted summary
        """
        integrity = self.verify_integrity()

        lines = [
            "Continuity Trail Summary",
            "=" * 50,
            f"Session ID: {self.session_id}",
            f"Checkpoints: {len(self.checkpoints)}",
            f"Current Hash: {self.current_hash}",
            f"Integrity: {'✓ Valid' if integrity['valid'] else '✗ Corrupted'}",
        ]

        if not integrity['valid']:
            lines.append(f"Breaks: {len(integrity['breaks'])}")

        lines.append("\nRecent Checkpoints:")
        for checkpoint in self.checkpoints[-5:]:
            lines.append(
                f"  [{checkpoint.checkpoint_id}] {checkpoint.timestamp[:19]} "
                f"({checkpoint.metadata.get('type', 'unknown')})"
            )

        return "\n".join(lines)

    def export_trail(self) -> List[Dict]:
        """Export complete trail."""
        return [cp.to_dict() for cp in self.checkpoints]

    def get_hash_trail(self) -> List[str]:
        """Get list of all hashes in order."""
        return [cp.data_hash for cp in self.checkpoints]

    def checkpoint_interaction(
        self,
        user_input: str,
        assistant_response: str,
        metadata: Optional[Dict] = None
    ) -> ContinuityCheckpoint:
        """
        Create checkpoint for a conversation interaction.

        Args:
            user_input: User's message
            assistant_response: Assistant's response
            metadata: Optional additional metadata

        Returns:
            New checkpoint
        """
        data = {
            "user_input": user_input,
            "assistant_response": assistant_response,
            "timestamp": datetime.now().isoformat()
        }

        if metadata:
            data["metadata"] = metadata

        return self.create_checkpoint(data, checkpoint_type="interaction")


# Singleton instance
_continuity_tracker_instance = None

def get_continuity_tracker(session_id: Optional[str] = None) -> ContinuityTracker:
    """Get or create singleton continuity tracker."""
    global _continuity_tracker_instance
    if _continuity_tracker_instance is None:
        _continuity_tracker_instance = ContinuityTracker(session_id)
    return _continuity_tracker_instance
