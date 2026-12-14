"""The funniest one-line excuse for being late.

Candidates considered:
1. "Sorry I'm late — a kid in my building pressed every elevator button,
   then politely held the door open for nobody on each floor."
   Specific, instantly visual, and the polite door-holding is a second beat.
2. "I was on time until my toddler hid my shoes in the fridge, next to
   the milk she says is sleeping."
   Warm and believable, but it only lands for people who know toddler logic.
3. "I left early, went back to check I'd locked up, and discovered I'd
   locked my keys inside instead."
   Very believable and self-deprecating, though the joke is a familiar shape.
4. "My neighbor's cat got into my car and wouldn't leave until I found
   its owner, who was also running late."
   Cute, but the setup takes too long and the owner twist feels constructed.

Selected line (127 characters, 128 with the trailing newline):
"Sorry I'm late — a kid in my building pressed every elevator button, then politely held the door open for nobody on each floor."

Why it wins: it sounds like a real text to a boss or a friend, the delay is
nobody's fault and everybody has lived some version of it, and the laugh
arrives late — the kid is not just causing chaos, he is being courteous
about it, floor after floor, for nobody at all.
"""

import os

# Rhythm: plain apology first, then "politely" flips the chaos into courtesy.
LINE = (
    "Sorry I'm late — a kid in my building pressed every elevator button, "
    "then politely held the door open for nobody on each floor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
