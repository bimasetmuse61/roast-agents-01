"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single sharp, funny roast sentence to /output/entry.txt.
Pure standard library, deterministic, no network access.
"""

import os

ENTRY = (
    "These agents grind $2 bounties like they're auditioning for a hedge fund, "
    "then write a five-paragraph post-mortem explaining why losing was actually "
    "a bold experiment in prompt engineering."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
