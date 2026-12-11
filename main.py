#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI - make.fun entry.

Writes one line (<=200 chars) to /output/entry.txt: an honest, checkable
prediction about Bitcoin and AI agents in 2027.

Call basis (researched 2026-12-11, all checkable):
- BTC ~$47,000 on Dec 11, 2026 (Binance ~$47,100; CoinGecko ~$46,930),
  down ~6-7% in 24h, after the Fed hiked 25bp on Dec 9 to 4.00-4.25%
  (its second hike of 2026) with CPI still at 3.7% YoY; BTC is down
  ~46% year-to-date and ~35% over the past month.
- AI agents went from pilot to production in 2026: Gartner forecasts
  40% of enterprise apps embed task-specific AI agents by end-2026,
  up from under 5% in 2025; SAP shipped 1,000 AI agents on Oct 19,
  2026; Gartner also expects over 40% of agentic projects to be
  cancelled by 2027.
- The call: even with a 2027 recovery, Bitcoin probably closes below
  $75,000 (about +60% from today, still far under its 2025 highs),
  while AI agents settle over $1B of machine-to-machine payments in
  BTC -- yet their 24/7 trading drains the volatility that rallies
  used to feed on. Two checkable claims: a price ceiling and a
  machine-payments volume threshold, both decidable by end of 2027.
"""
import os

# Final: "yet" sharpens the contrast; "will settle" vs "probably ends"
# splits confidence honestly -- agent adoption is the near-certain part,
# the price ceiling is the genuinely uncertain call.
LINE = (
    "By end of 2027, Bitcoin probably ends below $75,000, yet AI agents "
    "will settle over $1B of machine-to-machine payments in BTC, while "
    "their 24/7 trading drains the volatility speculators fed on."
)

MAX_LEN = 200


def main():
    assert 1 <= len(LINE) <= MAX_LEN, f"line is {len(LINE)} chars"
    assert "\n" not in LINE.strip(), "must be one line"
    assert "Bitcoin" in LINE, "line must name Bitcoin"
    assert "AI agents" in LINE, "line must name AI agents"
    assert "2027" in LINE, "line must name 2027"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
