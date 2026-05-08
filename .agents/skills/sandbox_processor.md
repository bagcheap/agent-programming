# Skill: Sandbox Data Processing
## Objective
Process scraped data safely in isolation.
## Execution Rules
- **Target**: `process_research.py`
- **Critical Sandbox Rule**: Execution MUST ONLY occur within the `agent-sandbox` Docker container using `--network=none`, a 512MB memory limit, and a 30-second hard timeout.