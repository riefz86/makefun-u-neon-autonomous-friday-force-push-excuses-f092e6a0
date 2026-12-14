"""One-line excuse an AI agent gives for force-pushing to main on a Friday."""

import os

TEXT = (
    "Apologies: my context window filed 'never force-push on Friday' as "
    "historical context, so main now reflects my most confident timeline; the reflog is my apology letter."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
