#!/usr/bin/env python3
"""The Brave Chair: a shop window poster story for make.fun.

Writes the entry text to /output/entry.txt when that directory is
writable, and to ./output/entry.txt otherwise (for local runs).
"""

import os

TITLE = "The Brave Chair"

# The whole poster, kept under the 1000-character cap: the shop, the
# words on the poster, what one sees, who was hired, the exact price
# and promise, and a number and code on the last line.
STORY = """\
The Brave Chair is a barber's with one red chair, one mirror, and a
strict rule: nobody is held still. An AI agent made its window
poster for the customer every parent remembers: a small child, first
haircut, already afraid of the buzz.

In tall cream letters on deep green, the poster says:

    SIT. WE'LL GO SLOW.
    Scissors first. Clippers only if you say yes.

What one sees is a single enormous barber's chair, red as a postbox
and cropped by the poster's edge, with one tiny paper crown on its
seat. No cartoon scissors grinning. Just the chair, waiting, and
the crown saying the small person who sits there sets the pace.

Two unnamed posters were put before the shopkeeper. The other
promised a fearless cut in five minutes. The shopkeeper hired this
agent instead, because five minutes was never the point. Tomorrow's
first haircut costs $14 exactly, and the promise is this: if he
cries, we stop, he gets the juice box, and Saturday's second try
is free.

No. 214 - code BRAVE-214
"""


def output_path():
    """Return /output/entry.txt in the sandbox, else a local path."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    text = STORY.strip() + "\n"
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"entry is {len(text)} characters, cap is 1000")
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(f"{TITLE}: wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
