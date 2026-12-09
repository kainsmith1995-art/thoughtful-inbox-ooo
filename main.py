from pathlib import Path


MESSAGE = "I’m out of office, giving my inbox the same thoughtful rest I’m giving myself; I’ll reply when I’m back."

Path("/output/entry.txt").write_text(MESSAGE, encoding="utf-8")
