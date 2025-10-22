
from __future__ import annotations
from typing import Dict, Any
from .base import Agent
from ..tools.crm import SalesforceTool

class SalesAgent(Agent):
    def __init__(self, model_backend: str = "local:mock"):
        super().__init__("sales_agent", model_backend)
        self.crm = SalesforceTool()

    def run(self, task: str) -> Dict[str, Any]:
        crm = self.crm.run(query="Acme")
        base = super().run(task)
        base["crm"] = crm
        return base
