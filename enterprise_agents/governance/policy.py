
from typing import Dict, Any

BLOCKED = ["password", "ssn"]

def enforce_policy(text: str) -> str:
    scrubbed = text
    for token in BLOCKED:
        scrubbed = scrubbed.replace(token, "[REDACTED]")
    return scrubbed
