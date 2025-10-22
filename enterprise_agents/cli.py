
import argparse, json
from .orchestration.orchestrator import Orchestrator

def main():
    parser = argparse.ArgumentParser(description="Enterprise Agents CLI")
    parser.add_argument("task", nargs="*", help="Task description")
    args = parser.parse_args()
    task = " ".join(args.task) or "analyze quarterly performance for NA"
    orch = Orchestrator()
    out = orch.handle(task)
    print(json.dumps(out, indent=2))
