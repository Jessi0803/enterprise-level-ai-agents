
from __future__ import annotations
from typing import Dict, Any, List, Optional
from ..models.factory import get_model
from ..memory.inmemory import InMemoryStore
from ..governance.policy import enforce_policy

class AgentContext:
    def __init__(self):
        self.memory = InMemoryStore()

class Agent:
    def __init__(self, name: str, model_backend: str = "local:mock"):
        self.name = name
        self.model = get_model(model_backend)
        self.ctx = AgentContext()

    def plan(self, task: str) -> List[Dict[str, Any]]:
        return [{"action": "think", "content": f"Plan for: {task}"}]

    def act(self, step: Dict[str, Any]) -> Dict[str, Any]:
        content = step.get("content", "")
        output = self.model.generate([{"role": "user", "content": content}])
        return {"agent": self.name, "output": enforce_policy(output["text"])}

    def run(self, task: str) -> Dict[str, Any]:
        plan = self.plan(task)
        results = [self.act(s) for s in plan]
        return {"agent": self.name, "results": results}
