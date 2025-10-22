
from enterprise_agents.orchestration.orchestrator import Orchestrator

def test_handle_basic():
    orch = Orchestrator()
    out = orch.handle("check crm account")
    assert "agent" in out
    assert "result" in out
