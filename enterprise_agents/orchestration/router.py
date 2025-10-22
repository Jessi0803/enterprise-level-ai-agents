
from typing import Dict, Any

def route(task: str) -> str:
    if "ticket" in task.lower():
        return "support_agent"
    if "account" in task.lower() or "crm" in task.lower():
        return "sales_agent"
    return "analyst_agent"
