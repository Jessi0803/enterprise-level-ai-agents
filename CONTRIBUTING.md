
# Contributing

1. Fork and create a feature branch.
2. Write tests for your change.
3. Run `make qa` locally (lint + type + tests).
4. Submit a PR with a clear description and checklist.

## Development
- Install dev deps: `pip install -e .[dev]`
- Run API: `uvicorn enterprise_agents.api.app:app --reload`
- Run tests: `pytest -q`
