#!/usr/bin/env python3
import sys
import os

def save_to_file(content, filename="research_report.txt"):
    try:
        with open(filename, "w") as f:
            f.write(content)
        return f"Successfully saved to {filename}"
    except Exception as e:
        return f"Error saving file: {str(e)}"

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("No content provided to save.")
    else:
        # We will pass the content as a single argument
        report_content = sys.argv[1]
        print(save_to_file(report_content))