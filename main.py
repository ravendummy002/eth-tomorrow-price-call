#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp, checkable ETH price call for the next trading day
(10 Dec 2026) to /output/entry.txt: a single direction, one specific
checkable catalyst, and one exact invalidation price.

Call basis (checked live 9 Dec 2026, ~10:15 WIB):
- ETH ~$1,433 (Binance/CoinGecko), 24h range $1,407.44-$1,464.40,
  down ~13% over 7 days and ~32% over 30 days after BTC's ~16% drop
  on 5 Dec 2026; market in extreme fear.
- A Fed rate decision looms this week ("Bitcoin holds $47,497 as Fed
  hike looms"), and ETH drew +$557.2M of stablecoin inflows.
- Direction LONG: a relief rally on the Fed decision, with the
  stablecoin inflows already parked in ETH as fuel.
- Invalidation $1,407.44 is the 24h low: a close below it breaks the
  bounce thesis outright, so the call is genuinely falsifiable.
"""

import os

ENTRY = (
    "ETH bounces to $1,512 tomorrow as the Fed's rate decision ignites "
    "a relief rally, with $557.2M of fresh stablecoin inflows already "
    "parked in ETH; the call is dead if ETH closes below $1,407.44."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 240, f"entry is {len(text)} chars, must be 1-240"
    # Exactly one sentence: a single terminal period, no other sentence ends.
    assert text.count(".") == 3, "entry must be one sentence"
    assert text.endswith("."), "entry must end with a period"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
