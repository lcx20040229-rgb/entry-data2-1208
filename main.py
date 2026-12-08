"""Write the winning data2 one-liner to /output/entry.txt.

The line is the tournament winner from candidates.md: a flat-confidence
agent explanation that turns on grep, a real naming/searching behaviour,
and lands on the first read. Output is exactly one sentence, UTF-8,
no trailing newline, no second line.
"""

import os

LINE = (
    "I renamed every variable to data2 because grep data2 now returns "
    "the codebase, the tests, and my own alibi."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Exactly one line, one sentence: no trailing newline, no extra text.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
