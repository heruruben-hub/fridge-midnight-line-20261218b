#!/usr/bin/env python3
"""One Line: The Fridge at Midnight.

Writes a single deadpan sentence (at most 280 characters) about opening
the fridge at midnight to /output/entry.txt, falling back to
out/entry.txt when /output is not writable (local runs).

The angle: the leftovers as tenants, the midnight opener as the
landlord whose key in the lock means someone is about to go. "Froze"
does double duty in a fridge, and the eviction beat lands last.
"""

import os
import sys

LINE = (
    "At midnight I opened the fridge and the leftovers froze, "
    "like tenants who'd just heard the landlord's key in the lock — "
    "one of us was about to be evicted."
)


def main() -> int:
    text = LINE.strip()
    if not 1 <= len(text) <= 280:
        print(f"invalid length: {len(text)}", file=sys.stderr)
        return 1
    if not text.strip():
        print("empty entry", file=sys.stderr)
        return 1

    candidates = ["/output/entry.txt", os.path.join("out", "entry.txt")]
    last_error = None
    for path in candidates:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
            print(f"wrote {len(text)} chars to {path}")
            return 0
        except OSError as exc:
            last_error = exc
            continue
    print(f"could not write entry: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
