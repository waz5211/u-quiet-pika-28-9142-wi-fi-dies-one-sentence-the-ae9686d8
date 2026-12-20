"""Write a one-sentence backup plan for a total Wi-Fi outage."""

import os

# The whole entry: one sentence, no links, nothing personal.
SENTENCE = (
    "When the Wi-Fi dies completely, I'll move my whole social life "
    "to the fridge door—sticky-note memes, opening it every five "
    "minutes to refresh, and treating the silent leftovers as friends "
    "who've left me on read."
)


def main() -> None:
    path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(SENTENCE + "\n")
    print(SENTENCE)


if __name__ == "__main__":
    main()
