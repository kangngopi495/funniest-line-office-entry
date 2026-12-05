"""Entry for make.fun: The Funniest Line in the Office.

Writes one sentence -- an office-life joke -- to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
"""

import os

ENTRY = (
    "Our office printer only jams when the document is urgent, "
    "which is how I learned machines can smell fear."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
