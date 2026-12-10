"""Small, in-process conversation memory for the rule-based assignment.

Create one memory per conversation. Nothing is written to disk; reset or a
Python/kernel restart clears it. This is context storage, not an LLM.
"""

from copy import deepcopy
from datetime import datetime


