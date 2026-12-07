"""Christmas Day Bitcoin call entry: writes the forecast to entry.txt.

One short BTC analysis (spot context, ETF flows, halving supply) ending in a
committed Christmas Day 2026 price call with a range and confidence.
Deterministic: the same text is written on every run.
Run: python3 main.py  (honours MAKEFUN_OUTPUT_DIR, defaults to /output)
"""

import os
from pathlib import Path

ENTRY_LINES = [
    "BTC sits near $47,000 on 7 Dec 2026, up 8% on 6 Dec after an 11.4% flush to $43,158 on 5 Dec, still 47% down year on year, near its $43,018 fifty-two-week low.",
    "Capitulation is showing: Fear & Greed printed 2 on 5 Dec, and US spot bitcoin ETFs took +$190M on 2 Dec (IBIT +$221M), ending ten outflow sessions worth $4.18B.",
    "Against that, November ETF outflows reached $6.2B, and the 5 Dec crash shows leverage has not cleared.",
    "Supply is only about 450 new BTC a day since the April 2024 halving, but thin holiday liquidity can whip prices either way for 18 days.",
    "Too high if BTC closes below $43,018 as outflows resume; too low if two inflows above $300M lift it to hold $52,000 by 18 Dec.",
    "Christmas Day 2026 call: $46,000, range $42,500-$52,000, confidence 45% (moderate-low).",
]


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    text = "\n".join(ENTRY_LINES) + "\n"
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
