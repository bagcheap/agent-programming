#!/usr/bin/env python3
import subprocess
import json

class ResearchSupervisor:
    def __init__(self, sandbox_image="agent-sandbox"):
        self.sandbox_image = sandbox_image

    def run_tool_on_host(self, tool_path, *args):
        """Runs a tool that requires host access (e.g., Internet)."""
        result = subprocess.run(
            ["python3", tool_path, *args],
            capture_output=True, text=True
        )
        return result.stdout

    def run_tool_in_sandbox(self, tool_script_name, input_data):
        """Runs a tool inside the hardened Docker container."""
        docker_cmd = [
            "docker", "run", "--rm",
            "--network", "none",
            "-v", f"{subprocess.os.getcwd()}/.agents/tools:/workspace:ro",
            self.sandbox_image,
            "python3", f"/workspace/{tool_script_name}", input_data
        ]
        result = subprocess.run(docker_cmd, capture_output=True, text=True)
        return result.stdout

    def execute_research_workflow(self, query):
        print(f"[*] Supervisor: Initiating research for '{query}'...")
        
        # Step 1: Search (Host)
        raw_json = self.run_tool_on_host(".agents/tools/tavily_search.py", query)
        
        # Step 2: Process (Sandbox)
        print("[*] Supervisor: Search complete. Entering Sandbox for processing...")
        summary = self.run_tool_in_sandbox("process_research.py", raw_json)
        
        return summary

if __name__ == "__main__":
    sup = ResearchSupervisor()
    final_report = sup.execute_research_workflow("biomedical applications of silica aerogels")
    print("\n--- FINAL RESEARCH SUMMARY ---")
    print(final_report)