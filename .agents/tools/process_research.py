#!/usr/bin/env python3
import json
import sys

def summarize_results(json_data):
    try:
        data = json.loads(json_data)
        results = data.get("results", [])
        
        summary = []
        for idx, item in enumerate(results, 1):
            title = item.get("title", "No Title")
            content = item.get("content", "")[:200] # Take first 200 chars
            summary.append(f"{idx}. {title}: {content}...")
            
        return "\n".join(summary)
    except Exception as e:
        return f"Error processing data: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("No data provided for processing.")
    else:
        # The Supervisor will pass the JSON string as the first argument
        print(summarize_results(sys.argv[1]))