"""Write a one-line excuse for forgetting a birthday to /output/entry.txt."""

import os

LINE = (
    "I typed 'happy birthday!!!' in the group chat, saw someone else "
    "had said it better, deleted mine, and somehow counted that as "
    "having shown up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
