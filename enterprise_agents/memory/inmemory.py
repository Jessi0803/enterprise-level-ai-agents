
from __future__ import annotations
from typing import Dict, Any, List
from .base import MemoryStore

class InMemoryStore(MemoryStore):
    def __init__(self):
        self._kv: Dict[str, Dict[str, Any]] = {}

    def put(self, key: str, value: Dict[str, Any]):
        self._kv[key] = value

    def get(self, key: str) -> Dict[str, Any]:
        return self._kv.get(key, {})

    def search(self, query: str, k: int = 5) -> List[Dict[str, Any]]:
        # naive search over keys
        matches = [v for k_, v in self._kv.items() if query.lower() in k_.lower()]
        return matches[:k]
