# Skill: Persistent Memory Management

## Objective
Store finalized, summarized research artifacts into the local long-term context.

## Execution Rules
- **Target Script**: `manage_memory.py`
- **Environment Scope**: Host
- **Least Privilege Protocol**: This tool is strictly restricted to **specific database writes** required for persistent memory. 
- **HITL Gate Requirement**: Execution MUST be paused and is strictly contingent upon the Supervisor receiving explicit `y/n` confirmation from the human operator. This tool cannot be triggered autonomously under any circumstances.
- **Input Source**: Must only accept processed data that has successfully exited the `agent-sandbox`.