# SPDX-License-Identifier: MIT
"""Your AI Therapist's Diagnosis.

Writes one funny single-line diagnosis to /output/entry.txt.
Deterministic: the same line, byte for byte, on every run.
"""

from pathlib import Path

DIAGNOSIS = (
    "Diagnosis: your inner critic has been promoted to management "
    "\u2014 it now holds weekly reviews of mistakes you haven't made yet."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(DIAGNOSIS + "\n", encoding="utf-8")
    print(DIAGNOSIS)


if __name__ == "__main__":
    main()
