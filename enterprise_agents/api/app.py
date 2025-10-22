
from fastapi import FastAPI
from pydantic import BaseModel
from ..orchestration.orchestrator import Orchestrator
from ..utils.config import load_config

app = FastAPI(title="Enterprise-Level AI Agents")
cfg = load_config()
orch = Orchestrator(model_backend=cfg.model_backend)

class Task(BaseModel):
    task: str

@app.post("/run")
def run_task(t: Task):
    return orch.handle(t.task)

@app.get("/health")
def health():
    return {"status": "ok"}
