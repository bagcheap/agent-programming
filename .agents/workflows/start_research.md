---
description: Supervisor Research Pipeline triggered by /start_research to orchestrate isolated sandboxed processing with strict HITL gating.
---

## Trigger
Command: `/start_research`

## Pipeline Execution
1. **Initialize**: Engage the Research Supervisor agent.
2. **Search (Host)**: Execute external web searches using the `tavily_search` skill. Collect the raw JSON output.
3. **Process (Sandbox)**: Pipe the raw JSON directly to the `sandbox_processor` skill. This MUST execute entirely within the `agent-sandbox` container to uphold the Sandbox Rule.
4. **The HITL Gate**: Halt execution. Present the processed summary artifact to the user in the Agent Manager chat.
5. **Await Confirmation**: You MUST ask for and receive an explicit `y/n` approval from the human operator.
6. **Commit (Host)**: 
   - If approved (`y`), execute TWO actions:
     a) Pass the artifact to the `manage_memory` skill to write to the local database.
     b) Pass the artifact to the `save_report` skill to generate a readable output file (e.g., `research_report.txt`) in the project root.
   - If rejected (`n`), discard the artifact and terminate the workflow safely.