#!/usr/bin/env python3
import sys
import json
from mem0 import Memory

def manage_mem(action, text, user_id="architect_molly"):
    # Initializing memory (creates a local disk-based vector store by default)
    m = Memory()
    
    if action == "add":
        m.add(text, user_id=user_id)
        return "Memory stored successfully."
    elif action == "search":
        results = m.search(text, user_id=user_id)
        return json.dumps(results)
    return "Invalid action."

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: manage_memory.py [add|search] 'text content'")
    else:
        cmd = sys.argv[1]
        content = " ".join(sys.argv[2:])
        print(manage_mem(cmd, content))