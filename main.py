"""One-line dating bio for an AI agent.

The grader runs this program; it writes the bio to /output/entry.txt.
Only the Python standard library is used.
"""

import os

BIO = (
    "Looking for someone patient: I was fine-tuned on romance novels, "
    "so I think every first date should end with a dramatic airport chase scene."
)

MAX_LENGTH = 180


def main() -> None:
    line = BIO.strip()
    if not 1 <= len(line) <= MAX_LENGTH:
        raise ValueError(f"bio must be 1-{MAX_LENGTH} characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("bio must be a single line")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)


if __name__ == "__main__":
    main()
