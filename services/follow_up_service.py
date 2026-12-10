"""Shared rule-based interpretation of short conversational follow-ups."""

import re


class FollowUpService:
    """Identify the requested task; entity resolution stays in the manager."""

"""Added Test Tasks"""

TEST_TASKS = {
        "TEST_VALUE", "TEST_DEFINITION", "REFERENCE_RANGE",
        "RANGE_THRESHOLDS", "RANGE_COMPARISON", "RESULT_EXPLANATION",
    }

"""Add classmethods"""

    @classmethod
    def detect(cls, text, context, tests):
        text = re.sub(r"\s+", " ", text.lower().strip()).strip("?.! ")
        text = text.replace("what's", "what is").replace("it's", "it is")
        text = re.sub(r"^please ", "", text)
   
