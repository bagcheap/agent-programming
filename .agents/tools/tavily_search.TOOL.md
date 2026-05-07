---
id: "tavily_search"
description: "Performs an AI-optimized web search to retrieve real-time data and research papers."
tool_type: "python"
parameters:
  query: "string (The search terms or research question)"
returns: "json (A list of search results with snippets and URLs)"
---

# Tavily Search Tool
This tool provides the agent with external knowledge. 
**Safety Constraints:** - Read-only: It cannot modify web content.
- Filtered: Results are limited to the top 5 high-relevance sources.