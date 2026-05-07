---
id: "process_research"
description: "Cleans and summarizes raw research JSON data. Must be run in the Docker sandbox."
tool_type: "python"
parameters:
  json_data: "string (Raw JSON from tavily_search)"
returns: "string (A formatted summary of findings)"
---

# Research Processor
This tool extracts the most relevant snippets from search results.
**Security:** This tool is designated for isolated execution only.