
from __future__ import annotations
from typing import List, Dict, Any

class ModelMessage(Dict[str, str]):
    role: str
    content: str

class ModelResponse(Dict[str, Any]):
    text: str

class BaseLLM:
    name: str = "base-llm"
    def generate(self, messages: List[ModelMessage], **kwargs) -> ModelResponse:
        raise NotImplementedError
