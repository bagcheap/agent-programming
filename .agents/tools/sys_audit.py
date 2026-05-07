#!/usr/bin/env python3
import platform
import sys
import json

def get_sys_info():
    info = {
        "os": platform.system(),
        "os_version": platform.mac_ver()[0],
        "python_version": sys.version.split()[0],
        "architecture": platform.machine()
    }
    return json.dumps(info)

if __name__ == "__main__":
    print(get_sys_info())