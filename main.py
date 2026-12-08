#!/usr/bin/env python3
"""Best AI Shorts Formula — Lock Hook, Caption & Retention.

Writes one repeatable AI Shorts formula (1-280 chars) to /output/entry.txt.
Stdlib only, no network. The text is written with no trailing newline so the
file stays exactly within the 280-character gate.
"""

import os

ENTRY = (
    "0-2s:06:00 alarm+wallet $41\u2192$58: 'AI farmed overnight\u20141 trade "
    "nearly wiped it.' CAP word-by-word bold sans bottom, $/time "
    "yellow=proof. 2-8 02:00 swap,8-14 03:30 stake,14-20 05:00 exit,20-24 "
    "gas fail,24-30 $58\u2192'Beat $60?'=loop. Runway/11Labs/CapCut 9:16 "
    "1080p30. Same frame+new Q"
)


def main():
    # Self-check the gate before writing: 1-280 chars, non-blank.
    assert 1 <= len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be blank"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
