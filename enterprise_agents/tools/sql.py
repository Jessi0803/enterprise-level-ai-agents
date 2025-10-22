
from .base import Tool
from typing import Dict, Any

MOCK_SALES = [
    {"region": "NA", "revenue": 1000},
    {"region": "EU", "revenue": 800},
]

class SQLTool(Tool):
    name = "sql"
    def run(self, sql: str) -> Dict[str, Any]:
        return {"rows": MOCK_SALES}
