#!/usr/bin/env python3
import os
import json
import sys
from tavily import TavilyClient
from dotenv import load_dotenv, find_dotenv

# Search for .env starting from this file's location and moving up
load_dotenv(find_dotenv())

def execute_search(query: str):
    # Try to get from environment (loaded via .env or shell export)
    api_key = os.getenv("TAVILY_API_KEY")
    
    if not api_key:
        # Debug info to help you troubleshoot
        cwd = os.getcwd()
        return json.dumps({
            "error": "Tavily API Key not found.",
            "debug_info": {
                "current_working_dir": cwd,
                "env_file_found": find_dotenv() != ""
            }
        })
    
    tavily = TavilyClient(api_key=api_key)
    
    try:
        response = tavily.search(query=query, search_depth="advanced", max_results=5)
        return json.dumps(response)
    except Exception as e:
        return json.dumps({"error": str(e)})

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "No query provided."}))
    else:
        search_query = " ".join(sys.argv[1:])
        print(execute_search(search_query))