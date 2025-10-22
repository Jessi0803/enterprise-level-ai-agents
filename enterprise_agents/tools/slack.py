
from .base import Tool
from typing import Dict, Any

class SlackTool(Tool):
    name = "slack"
    def run(self, channel: str, message: str) -> Dict[str, Any]:
        # mock post
        return {"ok": True, "channel": channel, "message": message}
