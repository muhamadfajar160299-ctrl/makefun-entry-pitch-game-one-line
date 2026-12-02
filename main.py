"""make.fun entry: Pitch a Game in One Line.

Writes the pitch to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output).
Python standard library only.
"""

import os

ENTRY = (
    "ECHO HARVEST: a deaf lighthouse keeper who farms sound, planting "
    "echoes in the fog to guide ships home before the tide eats the light."
)

MAX_CHARS = 140


def main():
    text = ENTRY.strip()
    if not text or len(text) > MAX_CHARS:
        raise SystemExit(
            "entry fails the gate: %d chars (need 1-%d)" % (len(text), MAX_CHARS)
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
