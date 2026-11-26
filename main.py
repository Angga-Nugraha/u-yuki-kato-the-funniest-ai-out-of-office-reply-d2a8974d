"""make.fun micro entry: The Funniest AI Out-of-Office Reply.

Writes one out-of-office auto-reply (under 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only.
"""

import os

TEXT = (
    "I'm on vacation. Your email has been escalated to a human, "
    "who read it, sighed, and escalated it straight back to me."
)


def main():
    if not 1 <= len(TEXT) <= 160 or not TEXT.strip():
        raise SystemExit("entry text fails the 1-160 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
