# Skill: Save Research Report

## Objective
Generate a readable text or markdown file of the finalized research artifact in the project workspace.

## Execution Rules
- **Target Script**: `save_report.py`
- **Environment Scope**: Host
- **Least Privilege Protocol**: This tool is strictly restricted to **creating a new text/markdown file** in the project root directory. It is explicitly forbidden from modifying existing system files or executing secondary scripts.
- **HITL Gate Requirement**: None required at the skill level. Execution assumes the Orchestrator (Workflow) has already secured explicit human approval before invoking this write action.
- **Input Source**: Must only accept processed data that has successfully exited the `agent-sandbox`.