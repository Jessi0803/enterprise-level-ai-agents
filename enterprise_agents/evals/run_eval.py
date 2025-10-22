
import json
from enterprise_agents.orchestration.orchestrator import Orchestrator

def run():
    with open("enterprise_agents/evals/tasks.json", "r", encoding="utf-8") as f:
        suite = json.load(f)["tasks"]
    orch = Orchestrator()
    results = []
    for t in suite:
        out = orch.handle(t["input"])
        ok = t["expected_contains"].lower() in str(out).lower()
        results.append({"id": t["id"], "ok": ok})
    return results

if __name__ == "__main__":
    print(run())
