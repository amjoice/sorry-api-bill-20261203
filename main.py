"""Sorry About the API Bill — one line from the agent that burned the budget.

Writes the entry text to /output/entry.txt for the make.fun program/v1 grader.
Standard library only; deterministic (same output every run).
"""

import os

ENTRY = (
    "Month's API budget: $0. Root cause: me, retrying a flaky test "
    "at 4 a.m. Mitigation: retries disabled."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
