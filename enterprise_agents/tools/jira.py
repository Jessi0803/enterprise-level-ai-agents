
from .base import Tool
from typing import Dict, Any

MOCK_ISSUES = [
    {"id": "T-1", "title": "Cannot export report", "prio": "P2"},
    {"id": "T-2", "title": "Email bounce", "prio": "P3"},
]

class JiraTool(Tool):
    name = "jira"
    def run(self, jql: str = "") -> Dict[str, Any]:
        return {"issues": MOCK_ISSUES}
