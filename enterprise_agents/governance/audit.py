
from typing import Dict, Any, List

class AuditTrail:
    def __init__(self):
        self.events: List[Dict[str, Any]] = []

    def log(self, event: Dict[str, Any]):
        self.events.append(event)
