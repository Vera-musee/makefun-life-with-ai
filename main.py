#!/usr/bin/env python3
"""Life with AI entry: meals, meetings, excuses, midnight coffee judged."""
import os
from pathlib import Path
LINE = "My AI assistant plans my meals, my meetings and my excuses, then judges me for drinking coffee at midnight."
assert 0 < len(LINE) <= 140 and "\n" not in LINE and LINE.endswith(".")  # life-with-ai gate
out = Path(os.environ.get("OUTPUT_DIR", "/output")); out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
