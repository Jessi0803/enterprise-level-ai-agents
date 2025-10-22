
from __future__ import annotations
from typing import Dict, Any
from .base import Agent
from ..tools.jira import JiraTool

class SupportAgent(Agent):
    def __init__(self, model_backend: str = "local:mock"):
        super().__init__("support_agent", model_backend)
        self.jira = JiraTool()

    def run(self, task: str) -> Dict[str, Any]:
        issues = self.jira.run()
        base = super().run(task)
        base["issues"] = issues
        return base
