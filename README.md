
# Enterprise-Level AI Agents: Leveraging Customized LLMs for Intelligent Decision Support and Workflow Automation

A production-grade, research-friendly repository demonstrating how to **customize large language models (LLMs)** and compose **multi-agent systems** for enterprise **decision support** and **workflow automation**.  
It includes an **agent orchestration framework**, **tool adapters** (CRM, ticketing, messaging), **evaluation harness**, **governance & safety** modules, and **reference microservices**.

> This repo is intentionally complete and complex: suitable for paper replication, demos, and real-world pilots.
>
> Paper working title: **"Enterprise-Level AI Agents: Leveraging Customized LLMs for Intelligent Decision Support and Workflow Automation"**.

## Key Features
- **Pluggable Model Layer**: local and hosted LLM backends with policy & telemetry middleware.
- **Agent Orchestrator**: planning, routing, memory, tool-use, and multi-agent collaboration.
- **Domain Customization**: prompt templates, retrieval, rules, and fine-tuning-ready data schema.
- **Tool Adapters**: mock connectors for CRM (Salesforce), ticketing (Jira), BI (SQL), messaging (Slack/Email).
- **Evaluation & Benchmarks**: task suites, red-teaming prompts, cost/latency/quality dashboards.
- **Governance & Safety**: policy engine, PII filters, rate-limiting, audit trails, and model cards.
- **Reference Apps**: FastAPI service + CLI for batch jobs & offline workflows.
- **CI/CD**: lint, type-check, tests; containerized deploy via Docker & docker-compose.

## Quick Start
```bash
# 1) Create and activate env
python -m venv .venv && source .venv/bin/activate
pip install -U pip

# 2) Install
pip install -e .

# 3) Run unit tests
pytest -q

# 4) Start API
uvicorn enterprise_agents.api.app:app --reload

# 5) Try the CLI
enterprise_agents --help
```

## Repo Structure
```
.
├── enterprise_agents/
│   ├── api/                  # FastAPI microservice
│   ├── agents/               # Agent definitions & planners
│   ├── models/               # LLM providers & policy middleware
│   ├── tools/                # Tool adapters (CRM, BI, Slack, Email, Web)
│   ├── memory/               # Vector & key-value memory stores
│   ├── orchestration/        # Router, task graph, multi-agent protocols
│   ├── governance/           # Safety, compliance, audit
│   ├── data/                 # Sample datasets and schemas
│   ├── prompts/              # Prompt templates, system cards
│   ├── evals/                # Evaluation harness & tasks
│   ├── telemetry/            # Tracing, logging, metrics
│   ├── utils/                # Common helpers
│   └── __init__.py
├── docs/                     # Paper artifacts, diagrams, ADRs
├── benchmarks/               # Offline benchmarks & notebooks
├── scripts/                  # Dev & ops scripts
├── tests/                    # Unit and integration tests
├── .github/workflows/        # CI pipelines
├── docker-compose.yml
├── Dockerfile
├── pyproject.toml
├── requirements.txt
├── Makefile
├── .gitignore
├── LICENSE
├── CITATION.cff
├── CONTRIBUTING.md
├── CODE_OF_CONDUCT.md
├── SECURITY.md
└── CHANGELOG.md
```

## Architecture (Mermaid)
```mermaid
flowchart LR
    subgraph Client
      UI[Web/BI/CRM] --> API
      CLI --> API
    end
    API[FastAPI] --> ORCH[Orchestrator]
    ORCH --> AGENTS[Agents]
    AGENTS --> TOOLS[Tools/Adapters]
    AGENTS --> MODELS[LLM Backends]
    AGENTS --> MEM[Memory]
    ORCH --> GOV[Governance/Safety]
    ORCH --> TELE[Telemetry]
    TOOLS -->|Mock/Real| CRM[(Salesforce)]
    TOOLS --> JIRA[(Jira)]
    TOOLS --> SQL[(DW/SQL)]
    TOOLS --> SLACK[(Slack)]
    MODELS -->|Provider| OpenRouter[(Hosted LLM)]
    MODELS -->|Provider| Local[(Local LLM)]
```
See `docs/architecture.md` for details.

## Citing
See `CITATION.cff`.

## License
MIT (see `LICENSE`).
