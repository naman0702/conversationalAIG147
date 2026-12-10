"Deterministic safety, compliance, and validation guidelines for the assignment assistant."

Rules cover common phrases, not unrestricted natural-language understanding.
No model, external API, diagnosis, or prescription is involved.
"""

import re

from services.report_service import (
    ReferenceRangeNotFoundError, TestNotFoundError,
)

class SafetyService:
    """Check requests before retrieval and explain unavailable data safely."""

    def check_request(self, message, intent):
        """Return a refusal for diagnosis/medicine requests, otherwise None."""
        text = message.lower()
        diagnosis = r"\b(diagnos\w*|do i have|what disease|am i suffering|have i got)\b"
        medicine = (
            r"\b(medicin\w*|medicat\w*|prescrib\w*|dosage|dose|drug|drugs)\b"
            r"|\b(should i|can i) take\b"
        )

