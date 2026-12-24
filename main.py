import os
line = "Sorry I'm late: my badge wouldn't scan, so security made me prove I work here by naming three meetings that could've been emails."
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
