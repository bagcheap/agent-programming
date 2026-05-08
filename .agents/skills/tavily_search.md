# Skill: Tavily Search Integration

## Objective
Execute external web searches to gather raw data on requested research topics.

## Execution Rules
- **Target Script**: `tavily_search.py`
- **Environment Scope**: Host
- **Least Privilege Protocol**: This tool is strictly restricted to **read-only API calls**. It is explicitly forbidden from executing any write actions, file creations, or local environment modifications.
- **Data Flow**: Output must be returned as raw JSON to the orchestrator, which will subsequently pipe the data exclusively to the `agent-sandbox` for processing.