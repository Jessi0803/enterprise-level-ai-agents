
from __future__ import annotations
from .mock import MockLLM
from .base import BaseLLM

def get_model(backend: str) -> BaseLLM:
    # backend like "local:mock" or "hosted:provider"
    if backend.startswith("local"):
        return MockLLM()
    # Placeholder: extend for hosted providers with auth & policies
    return MockLLM()
