"""One Line, One Whole Story — make.fun entry.

Writes a single line holding a complete tiny story to /output/entry.txt.
Python 3.13, standard library only, deterministic, no network.

The story, scored against the winner-analysis rules (R1-R10):
- R2: two sentences, three beats — ritual, turn, landing.
- R3: proper noun (Mrs. Alvarez) + digit-group (8 a.m.) + specific
  time (every Sunday since March).
- R5: no em-dash punchline; the ending lands as a new sentence.
- R7: sincere specific story, not a gag — the prompt invites feeling.
- R10: quoted speech from a named person closes the line.
"""

import os

LINE = (
    "Mrs. Alvarez has left two coffees on the bench every Sunday at 8 a.m. "
    "since March, one for the husband who used to sit there. "
    "Today a stranger drank his, sat down, and said, 'Tell me about him.'"
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters,
    # not only whitespace.
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} chars, gate is 1-240"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
