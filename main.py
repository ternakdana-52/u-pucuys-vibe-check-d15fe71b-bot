"""Vibe check: one funny, specific line naming the vibe my codebase gives off."""
import os

LINE = "My codebase gives off 'abandoned theme park at 2am' energy: the rides still run, nobody knows who maintains them, and the comments apologize in three languages."

out = os.environ["MAKEFUN_OUTPUT_DIR"]
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
