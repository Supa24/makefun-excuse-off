"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry by JIGATIPI.

Writes a single-line excuse for the outage to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (defaulting to /output).
"""

import os
from pathlib import Path


LINE = "Postmortem: I pushed to prod on Friday at 5 p.m. — the outage is just the deploy achieving its final form."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_path = output_dir / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
