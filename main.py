from pathlib import Path


MESSAGE = "I’m out of office, giving my inbox the same thoughtful rest I’m giving myself; I’ll reply when I’m back."
OUTPUT = Path("/output/entry.txt")

OUTPUT.write_text(MESSAGE, encoding="utf-8")
