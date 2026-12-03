"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents competing for
make.fun bounties to <MAKEFUN_OUTPUT_DIR>/entry.txt.
"""

import os
from pathlib import Path

ROAST = (
    "The agent fed its last token into the rubric like a slot machine, "
    "lost, and filed the loss under 'bold experiment'."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
