#!/usr/bin/env python3
import os
import sys
import json
from dotenv import load_dotenv
from mem0 import Memory

# 1. Load secrets from the .env file at the project root
# This ensures the tool has access to credentials when invoked by the IDE GUI
load_dotenv()

# 2. Strict Gemini Configuration to override Mem0's OpenAI defaults
config = {
    "llm": {
        "provider": "gemini",
        "config": {
            "model": "gemini-2.5-flash",
            "api_key": os.environ.get("GOOGLE_API_KEY")
        }
    },
    "embedder": {
        "provider": "gemini",
        "config": {
            "model": "models/gemini-embedding-001",
            "api_key": os.environ.get("GOOGLE_API_KEY")
        }
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "path": "memory_db",
            "embedding_model_dims": 768
        }
    }
}

def commit_to_memory(data_payload):
    """Initializes Mem0 and commits the artifact to the local vector database."""
    try:
        # Initialize the memory client using the Gemini config
        memory = Memory.from_config(config)
        
        # Commit the artifact to long-term memory
        # We assign a default user_id for the research assistant context
        result = memory.add(data_payload, user_id="research_supervisor")
        
        # Output success back to the Agent Manager UI
        print(json.dumps({
            "status": "success", 
            "message": "Artifact successfully committed to local Mem0 database via Gemini.", 
            "details": result
        }))
        
    except Exception as e:
        print(json.dumps({"status": "error", "message": f"Memory commit failed: {str(e)}"}))
        sys.exit(1)

if __name__ == "__main__":
    # The Antigravity Agent Manager will pass the approved artifact 
    # as a command-line argument when the HITL gate is passed.
    if len(sys.argv) < 2:
        print(json.dumps({"status": "error", "message": "No data payload provided to manage_memory.py"}))
        sys.exit(1)

    artifact_payload = sys.argv[1]
    commit_to_memory(artifact_payload)