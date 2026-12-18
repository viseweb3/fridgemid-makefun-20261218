"""Write the one-line fridge entry to /output/entry.txt.

One sentence, 168 characters, comfortably under the 280 limit. The joke:
midnight fridge-opening as an interrogation, and the only witness is the
leftover rice, which has seen this exact hope before — at dinner.
"""

import os

ENTRY = (
    "At midnight I open the fridge like it owes me answers, and all it "
    "shows me is the leftover rice, judging me for expecting a "
    "different life than the one I had at dinner."
)


def main() -> None:
    assert len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.endswith("."), "one sentence, full stop included"
    assert ENTRY.count(".") == 1, "must stay a single sentence"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
