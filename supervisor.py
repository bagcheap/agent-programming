#!/usr/bin/env python3
import subprocess
import json
import os

class ResearchSupervisor:
    def __init__(self, sandbox_image="agent-sandbox"):
        self.sandbox_image = sandbox_image

    def run_tool_on_host(self, tool_path, *args):
        result = subprocess.run(["python3", tool_path, *args], capture_output=True, text=True)
        return result.stdout.strip()

    def run_tool_in_sandbox(self, tool_script_name, input_data):
        docker_cmd = [
            "docker", "run", "--rm", "--network", "none",
            "-v", f"{os.getcwd()}/.agents/tools:/workspace:ro",
            self.sandbox_image, "python3", f"/workspace/{tool_script_name}", input_data
        ]
        result = subprocess.run(docker_cmd, capture_output=True, text=True)
        return result.stdout.strip()

    def get_approval(self, action_description):
        print(f"\n[!!!] APPROVAL REQUIRED: The agent wants to {action_description}.")
        return input("Proceed? (y/n): ").lower().strip() == 'y'

    def execute_complete_workflow(self, query):
        print(f"[*] Supervisor: Checking memory for '{query}'...")
        # 1. Search Memory (Host)
        past_memories = self.run_tool_on_host(".agents/tools/manage_memory.py", "search", query)
        print(f"[*] Context Found: {past_memories}")

        # 2. Search Web (Host)
        raw_json = self.run_tool_on_host(".agents/tools/tavily_search.py", query)
        
        # 3. Process (Sandbox)
        summary = self.run_tool_in_sandbox("process_research.py", raw_json)
        print(f"\n--- PREVIEW ---\n{summary}\n")
        
        # 4. Save to File (HITL)
        if self.get_approval("SAVE this report to disk"):
            self.run_tool_on_host(".agents/tools/save_report.py", summary)
            
        # 5. Commit to Memory (HITL)
        if self.get_approval(f"REMEMBER these findings about '{query}'"):
            self.run_tool_on_host(".agents/tools/manage_memory.py", "add", f"Recent research on {query} noted: {summary[:100]}")

if __name__ == "__main__":
    sup = ResearchSupervisor()
    sup.execute_complete_workflow("high-strength aerogel composites")