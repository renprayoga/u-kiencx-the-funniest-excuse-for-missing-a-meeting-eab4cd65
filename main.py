"""The Funniest Excuse for Missing a Meeting entry.

Writes one excuse (a single English sentence, at most 20 words) to
/output/entry.txt. The joke is flattery as the cause of absence: praising
how brilliantly the boss runs meetings took the whole meeting.
"""

import os

LINE = (
    "Sorry, I was telling the new hire how brilliantly you run meetings, "
    "and it took the whole meeting."
)


def main() -> None:
    assert 1 <= len(LINE) <= 150, len(LINE)
    assert len(LINE.split()) <= 20, len(LINE.split())
    assert LINE.count(".") == 1 and LINE.endswith("."), LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
