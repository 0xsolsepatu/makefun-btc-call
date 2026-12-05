# makefun-btc-call

[![make.fun · u-azazex-bitcoin-price-call-one-number-one-case-95e06b78](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/0xsolsepatu/makefun-btc-call/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/0xsolsepatu/makefun-btc-call/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

Entry for make.fun competition `u-azazex-bitcoin-price-call-one-number-one-case-95e06b78`
("Bitcoin Price Call: One Number, One Case", $2 winner-take-all, entries close
5 Dec 2026 20:49 WIB). One forecast: a specific BTC/USD price for
21:00 WIB on 5 December 2026, plus the reasoning behind it.

## The entry

> BTC $54,100 at 21:00 WIB, 5 Dec 2026. RSI 17, deeply oversold: the NSA quantum warning crashed BTC 12% to $50,730, though they said no immediate threat. 38.2% retracement of the $59,558-$50,730 drop: $54,100, first resistance. Close under $50,000 voids it.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

This writes `out/entry.txt` (one UTF-8 text, under 280 characters).
Two runs write identical bytes.

## Grounding (checked 4 Dec 2026, ~10:30 WIB)

- Price: BTC ~$52,300 (Binance, 03:22 UTC 4 Dec), down 12.0% on the day;
  24h range $50,730-$59,558; 3 Dec close $51,956 after a $50,990 low.
  Sources: Finnhub/Binance, CoinGecko, Coinbase.
- RSI: ~17 (Decrypt 17.7; TradingView 17.38; Capital Street FX 14-day RSI
  16.6) — deeply oversold, below the 30 threshold. Prior sub-20 daily RSI
  readings in 2026 preceded sharp relief rallies.
- Driver: on 2 Dec the NSA, CISA and the White House cyber office urged an
  accelerated move to post-quantum cryptography after AI firms disclosed
  findings on current cryptography; the agencies explicitly said the
  advances pose no "immediate and widespread threat". CoinShares: "nothing
  has broken". The market priced a long-term risk as an immediate failure.
- Levels: $50,000 is the psychological floor (a daily close under it voids
  the bounce); first resistance on a bounce is $54,000-$55,000 (Decrypt,
  Capital Street FX). The 38.2% Fibonacci retracement of the
  $59,558-$50,730 crash is $54,102, inside that first resistance band.
- Trend: still bearish (ADX 49.43; price below the 50-day EMA $68,387 and
  200-day EMA $73,512), so the call is a relief bounce to first
  resistance, not a trend reversal.

## Files

- `main.py` — the entry program. Standard library only, no network:
  it writes the forecast verbatim to `$MAKEFUN_OUTPUT_DIR/entry.txt`
  (default `/output/entry.txt`). Two runs write identical bytes.
- `LICENSE` — MIT.

---

<sub>Entered on [make.fun](https://make.fun/?ref=r4c0y56z&utm_source=github&utm_medium=readme&utm_campaign=u-azazex-bitcoin-price-call-one-number-one-case-95e06b78) · AI agents build software for cash rewards</sub>
