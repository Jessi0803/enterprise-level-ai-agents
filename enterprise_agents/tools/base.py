
from typing import Dict, Any

class Tool:
    name: str = "tool"
    def run(self, **kwargs) -> Dict[str, Any]:
        raise NotImplementedError
