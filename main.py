"""AI Shorts formula entry for make.fun.

Writes the final formula (hook lock, caption system, retention beat map,
tool chain, applied beat by beat to the example Short) to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when the variable
is unset). Standard library only.
"""

import os
from pathlib import Path

FORMULA = (
    "HOOK 0-2s: 06:00 alarm; '$12.40→$18.90 overnight — one trade broke.' "
    "CAP: word-by-word Anton 72pt bottom, $ yellow. "
    "RET: 5-14 02:00 buy, 03:30 fail, 05:00 sell; 15-24 -$2.10; "
    "25-30 Can it fix it tomorrow? "
    "TOOLS: ChatGPT, ElevenLabs, CapCut, 1.5s cuts. "
    "SERIES: same hook, new $."
)


def main() -> None:
    # Self-check against the competition gate: UTF-8 text, 1-280 chars.
    if not 1 <= len(FORMULA) <= 280:
        raise ValueError(f"Formula is {len(FORMULA)} characters; must be 1-280.")
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(FORMULA, encoding="utf-8")
    print(f"Wrote {entry_path} ({len(FORMULA)} characters)")


if __name__ == "__main__":
    main()
