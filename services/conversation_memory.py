"""Small, in-process conversation memory for the rule-based assignment.

Create one memory per conversation. Nothing is written to disk; reset or a
Python/kernel restart clears it. This is context storage, not an LLM.
"""

from copy import deepcopy
from datetime import datetime

class ConversationMemory:
    """Keep active entities, completed turns, and an unfinished request."""

    def __init__(self):
        self.context = {}
        self.history = []
        self.pending_request = None
        self.reset()

    def reset(self):
        """Clear all session state while preserving container references."""
        self.context.clear()
        self.context.update({
            "current_report_id": None,
            "current_test": None,
            "last_intent": None,
            "last_response": None,
        })
        self.history.clear()
        self.pending_request = None

