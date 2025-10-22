
from .base import Tool
from typing import Dict, Any, List

MOCK_ACCOUNTS = [
    {"id": "A-100", "name": "Acme Corp", "status": "Active"},
    {"id": "A-200", "name": "Globex Inc", "status": "Prospect"},
]

class SalesforceTool(Tool):
    name = "salesforce"
    def run(self, query: str = "") -> Dict[str, Any]:
        hits = [a for a in MOCK_ACCOUNTS if query.lower() in a["name"].lower()]
        return {"results": hits or MOCK_ACCOUNTS}
