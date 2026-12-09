#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one sentence (at most 160 characters) to /output/entry.txt:
an exact SOL/USD price call for tomorrow, Thursday Dec. 10, 2026,
plus the single catalyst behind it.

The call fades today's +6% pre-FOMC squeeze (SOL $62.48 at
15:16 UTC on Dec. 9, intraday high $63.27) on one concrete seller:
Dec. 8's $12.2M spot-ETF outflow, the first since Nov. 30, whose
redemption authorized participants work by selling roughly
201,000 SOL into a book perp longs have already stretched.

Standard library only. No network, no secrets, deterministic: every
run writes byte-identical output.
"""

import os
import re
import sys

# Final entry (155 characters): exact level ($59.87), exact day
# (Thursday, Dec. 10), one catalyst (the ETF redemption) with the
# mechanism named — who sells (APs), how much (~201,000 SOL), and
# into what (a book perp longs paid up +6% before the FOMC).
ENTRY = (
    "SOL closes Thursday, Dec. 10 at $59.87, as APs work Dec. 8's "
    "$12.2M ETF redemption and sell ~201,000 SOL into a book where "
    "perp longs paid up +6% pre-FOMC."
)

LIMIT = 160


def validate(text: str) -> str:
    """Mirror the sealed gate: UTF-8, 1-160 chars, not only whitespace."""
    text = text.strip()
    if not text:
        raise ValueError("entry is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} characters, over {LIMIT}")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    # The brief, checked in code: one sentence (a single terminal
    # period; "Dec." abbreviations aside), an exact SOL/USD level,
    # and the day named outright.
    if not text.endswith(".") or ". " in text.replace("Dec. ", ""):
        raise ValueError("entry must be exactly one sentence")
    if not re.search(r"\$\d+\.\d{2}\b", text):
        raise ValueError("entry must name an exact dollar level")
    if "Thursday, Dec. 10" not in text:
        raise ValueError("entry must name the day it calls")
    return text


def main() -> int:
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    payload = (text + "\n").encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(payload)

    # Verify what was written, byte for byte.
    with open(out_path, "rb") as f:
        if f.read() != payload:
            print("verification failed: entry.txt mismatch", file=sys.stderr)
            return 1
    print(f"wrote {out_path}: {len(text)} characters")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
