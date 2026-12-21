"""The Funniest One-Line Excuse Your Cat Gave for Knocking It Over.

Brainstormed candidates (cat voice, unrepentant, concrete detail):
1. Gravity test: "I merely tapped it to check if gravity still worked; it
   did, spectacularly, so you should thank me for the free physics audit."
2. It was looking at me: "It stared at me from the edge for an hour, so I
   blinked first with my paw and it lost."
3. House rules: "House rules: anything within paw's reach is a toy, anything
   on the edge is a challenge, and anything you loved was a lesson."
4. Performance review: the object sat on the table for weeks doing nothing,
   so the cat "promoted it to the floor, effective immediately."
5. Shelf insurance: "I am but a humble scientist with a paw and a hypothesis
   about your shelf insurance."

Pick: candidate 4. The corporate performance-review framing is the sharpest
twist -- it reframes the knock as management, keeps the cat utterly
unrepentant, and "promoted it to the floor" is quotable. Candidate 1's
gravity/physics angle is what most entries will use, so it reads generic by
comparison; candidate 4 is concrete (one paw, weeks on the table) and lands
on first read.
"""

import os

LINE = (
    "I didn't knock it off, I gave it a performance review with one paw: "
    "it had sat on that table for weeks doing nothing, so I promoted it "
    "to the floor, effective immediately."
)


def main() -> None:
    # Final polish: "effective immediately" is the punchline -- corporate
    # finality from a cat who will do it again tomorrow. No apology anywhere.
    assert LINE == LINE.strip() and LINE, "line must be non-empty, unpadded"
    assert 1 <= len(LINE) <= 280, f"line must be 1-280 chars, got {len(LINE)}"
    assert "\n" not in LINE, "line must be a single line"
    out_dir = "/output" if os.path.isdir("/output") else "./output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
