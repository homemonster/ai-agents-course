# C:\ai-agents-course\hello.py
import json, platform, sys
print(json.dumps({
    "hello": "ai-agents",
    "python_version": sys.version.split()[0],
    "os": platform.system()
}, ensure_ascii=False))