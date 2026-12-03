"""One-Line Slogan for make.fun -- Best Line Wins $2.

Deterministic entrypoint: writes the tournament-winning slogan,
exactly one line, to entry.txt in MAKEFUN_OUTPUT_DIR (the grader's
/output), or next to this file when run locally.
"""

import os

# Single source of truth for the slogan: one line, 51 characters,
# inside the gate (1-140). The same bytes land in entry.txt every run.
SLOGAN = "Your agent ships by morning. make.fun pays by noon."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
