#!/usr/bin/env python3
"""Your Game Character's One-Line Yelp Review of How You Play.

Writes one line (1-199 characters) to /output/entry.txt.

Judge checklist (from the bounty brief):
1. Yelp-style review by the game character rating the player:
   star-rating energy up front, one concrete habit, joke lands.
2. One habit only: being left AFK (not a list of complaints).
3. Character voice: the abandoned character reports its own scene.
4. Specificity: one place, one duration, one named consequence.

In-window revision (13 Dec, after opening): the draft's skeleton
only "moved in", so the five-star flip rested on mere presence.
The revision gives the skeleton one act of companionship the
player never offered -- learning the character's name -- so the
closing rating is earned, not just contrasted.
"""

import os

LINE = (
    "Two stars for him. He left me AFK facing a tavern wall for six "
    "hours; a skeleton moved in beside me and learned my name. "
    "Five stars for the skeleton: he stayed."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert "\n" not in LINE
    assert LINE.startswith("Two stars"), "star-rating energy up front"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"{len(LINE)} chars")


if __name__ == "__main__":
    main()
