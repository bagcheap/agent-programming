---
id: "save_report"
description: "Saves the processed research summary to a local .txt file."
tool_type: "python"
parameters:
  content: "string (The text to be saved)"
returns: "string (Confirmation message)"
---

# Save Report Tool
**Safety Level: WRITE ACCESS**
This tool modifies the local filesystem. It must NEVER be called without a Human-In-The-Loop (HITL) approval gate.