from pathlib import Path

text = "I missed the meeting because an orange exploded in my bag and my notes now smell like evidence.\n"
out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(text, encoding="utf-8")
