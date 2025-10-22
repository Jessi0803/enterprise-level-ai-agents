
.PHONY: qa lint type test api

qa: lint type test

lint:
	python -m pip install ruff
	ruff check enterprise_agents tests

type:
	python -m pip install mypy types-requests types-PyYAML
	mypy enterprise_agents

test:
	python -m pip install -r requirements.txt
	pytest -q

api:
	uvicorn enterprise_agents.api.app:app --reload
