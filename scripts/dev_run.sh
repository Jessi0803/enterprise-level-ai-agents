
#!/usr/bin/env bash
set -euo pipefail
uvicorn enterprise_agents.api.app:app --reload
