
from __future__ import annotations
from typing import Dict, Any
from .base import Agent
from ..tools.sql import SQLTool

class AnalystAgent(Agent):
    def __init__(self, model_backend: str = "local:mock"):
        super().__init__("analyst_agent", model_backend)
        self.sql = SQLTool()

    def run(self, task: str) -> Dict[str, Any]:
        data = self.sql.run(sql="SELECT region, revenue FROM sales")
        base = super().run(task)
        base["bi"] = data
        return base
