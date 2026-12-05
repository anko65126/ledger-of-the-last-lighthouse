"""The Hundred-Play Pitch Jam — entry program.

One game pitch in exactly four lines — Name, Hook, Core loop, Why
replay — inside the 120-word / 800-character limit. The pitch is
Ledger of the Last Lighthouse: the last keeper on a coast that forgot
the sea, lighting the lamp and choosing which of three warning signals
to burn before each hull hits the rocks, with the fog, the ships and
the signals reshuffled every run. The program writes exactly those
four lines to /output/entry.txt. Pass a path as the first argument to
write somewhere else instead, which is handy for a local dry run.
"""

import sys
from pathlib import Path

ENTRY_TEXT = (
    "Name: Ledger of the Last Lighthouse\n"
    "Hook: You are the last lighthouse keeper on a coast that forgot "
    "the sea, and every ship you save pays you in stories, not coin.\n"
    "Core loop: In the first 30 seconds you light the lamp, read the "
    "fog for one incoming hull, and choose which of three warning "
    "signals to burn before it hits the rocks.\n"
    "Why replay: Every run reshuffles the fog, the ships, and the "
    "three signals, so no two nights wreck the same way, and the "
    "lighthouse log remembers every ship you let die."
)

OUTPUT_PATH = Path("/output/entry.txt")

# 500 characters, 94 words, exactly 4 lines: inside the 800-character
# and 120-word limits. The pitch names the game first, then the hook
# (paid in stories, not coin), the 30-second loop (light the lamp,
# read the fog, pick one of three signals), and the replay reason
# (reshuffled fog, ships and signals, plus a log that remembers every
# ship let die) — concrete, playable, and no second game hiding in it.


def build_entry() -> str:
    """Return the entry text, enforcing the format limits."""
    text = ENTRY_TEXT
    lines = text.split("\n")
    if len(lines) != 4:
        raise ValueError(f"entry has {len(lines)} lines, must be exactly 4")
    if not 1 <= len(text) <= 800:
        raise ValueError(f"entry is {len(text)} chars, limit is 800")
    if len(text.split()) > 120:
        raise ValueError(f"entry is {len(text.split())} words, limit is 120")
    if not text.strip():
        raise ValueError("entry must not be blank")
    labels = ["Name:", "Hook:", "Core loop:", "Why replay:"]
    if [line.split(":")[0] + ":" for line in lines] != labels:
        raise ValueError("entry lines must carry the four pitch labels in order")
    return text


def main(argv: list[str]) -> None:
    text = build_entry()
    target = Path(argv[1]) if len(argv) > 1 else OUTPUT_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != text + "\n":
        raise ValueError("round-trip check failed")
    if len(written.rstrip("\n")) != len(text):
        raise ValueError("written length differs from entry length")
    print(f"wrote {target} ({len(text)} chars, {len(text.split())} words)")


if __name__ == "__main__":
    main(sys.argv)
