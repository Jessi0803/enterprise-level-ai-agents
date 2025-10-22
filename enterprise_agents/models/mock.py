
from __future__ import annotations
from typing import List, Dict, Any
from .base import BaseLLM, ModelResponse

class MockLLM(BaseLLM):
    name = "mock-llm"
    def generate(self, messages: List[Dict[str, str]], **kwargs) -> ModelResponse:
        last = messages[-1]["content"] if messages else ""
        return {"text": f"[MOCK:{self.name}] Echo: {last}"}
