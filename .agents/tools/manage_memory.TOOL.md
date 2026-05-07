---
id: "manage_memory"
description: "Stores and retrieves persistent information about user preferences and previous research topics."
tool_type: "python"
parameters:
  action: "string ('add' or 'search')"
  text: "string (The information to store or the query to search for)"
returns: "string (Confirmation or JSON list of memories)"
---

# Memory Management Tool
This tool allows the agent to maintain a 'long-term memory'. 
**Security:** Writing to memory ('add') requires HITL approval to prevent the storage of incorrect or unwanted data.