#!/usr/bin/env python3
"""Call the Bitcoin number.

make.fun bounty u-clever-harbor-75-call-the-bitcoin-number-858dd2c2:
write one Bitcoin price call for 00:00 UTC on 8 December 2026 to
/output/entry.txt -- a definite number plus one sentence of reasoning.

The call was set at build time from live market data on 6 December 2026
(~10:00 UTC): BTC ~$44,600 (Binance US $44,604.89; Coinbase $44,557.58),
24h range $40,843-$45,000, after a $4.48B liquidation cascade flushed
price to $40,833 on 5 December and OpenAI and Anthropic debunked the
quantum scare behind the slide. The graded sandbox has no network, so the
call is baked into this program at build time and written out verbatim.
"""

import os

ENTRY = (
    "Bitcoin $48,900 at 00:00 UTC on 8 December 2026: the $4.48B "
    "liquidation cascade to $40,833 wiped out leveraged longs, and with "
    "OpenAI and Anthropic debunking the quantum scare, short covering "
    "lifts the $44,600 rebound toward the $50,000 level lost on Thursday."
)


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"entry is {len(text)} chars, gate is 1-280")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    main()
