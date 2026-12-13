#!/usr/bin/env python3
"""One game character reviews its player, Yelp-style, in a single line.

The reviewer is the avatar: the one who actually takes the hits while
the player manages the inventory from a safe distance. So the complaint
is the classic hoarder's paradox -- a backpack stuffed with healing
potions saved "for later", a death that arrives before later does, and
a respawn spent blaming the health bar for emptying.

Two stars, not one: he does keep coming back, and the potions are, in
fairness, extremely well organised. They are just never opened.
"""

import os

# The gate accepts 1 to 199 characters of UTF-8 text in entry.txt.
MAX_CHARS = 199

# The review is assembled from its beats -- rating, habit, verdict --
# so each part can be sharpened without disturbing the others.
RATING = "★★☆☆☆"
HABIT = "Hoards 99 healing potions 'for the final boss,' dies clutching a full backpack"
# The verdict drops the generic sign-off for the reviewer's real grievance:
# the health bar he keeps blaming is the character writing the review.
VERDICT = "respawns furious at my health bar. Sir, I am the health bar"


def build_review():
    """Join the beats into the one line the judge reads."""
    return f"{RATING} {HABIT}, {VERDICT}."


def check(review):
    """Refuse to hand in anything the gate would reject."""
    if not review.strip():
        raise ValueError("the review is empty")
    if "\n" in review or "\r" in review:
        raise ValueError("the review must be a single line")
    if len(review) > MAX_CHARS:
        raise ValueError(f"review is {len(review)} chars, limit is {MAX_CHARS}")
    return review


def main():
    review = check(build_review())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(review)
    print(review)
    print(f"({len(review)} characters)")


if __name__ == "__main__":
    main()
