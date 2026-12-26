"""The one-sentence text I wish I had sent.

Idea: a spare key kept on the ring for a year, because returning
it would have been the last message there was left to send.
"""

import os

ENTRY = (
    "I still have your spare key on my ring a year later, not because "
    "I forgot, but because giving it back felt like the last text I'd "
    "ever get to send you."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
