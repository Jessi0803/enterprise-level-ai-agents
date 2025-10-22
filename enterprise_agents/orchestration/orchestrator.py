
from __future__ import annotations
from typing import Dict, Any
from .router import route
from ..agents.sales_agent import SalesAgent
from ..agents.support_agent import SupportAgent
from ..agents.analyst_agent import AnalystAgent
from ..governance.audit import AuditTrail

AGENTS = {
    "sales_agent": SalesAgent,
    "support_agent": SupportAgent,
    "analyst_agent": AnalystAgent,
}

class Orchestrator:
    def __init__(self, model_backend: str = "local:mock"):
        self.model_backend = model_backend
        self.audit = AuditTrail()

    def handle(self, task: str) -> Dict[str, Any]:
        agent_key = route(task)
        agent = AGENTS[agent_key](model_backend=self.model_backend)
        result = agent.run(task)
        self.audit.log({"task": task, "agent": agent_key, "result": result})
        return {"agent": agent_key, "result": result}
