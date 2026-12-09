# BUILD_LOG — u-bryanphan-sol-tomorrow-the-sharpest-one-line-call-a809fbd4

- Bounty: SOL Tomorrow: The Sharpest One-Line Call ($2, program/v1,
  media text). Verified from detail API 2026-12-09: opensAt
  2026-12-09T15:15:00Z (already open; builder session started after
  opening), deadline 2026-12-10T15:15:00Z, entryFeeUsd null /
  entryFeesUsd "0.00" (free), escrowLock held_base_units 2000000
  (funded), acceptingSubmissions true. Blind round 1 cutoff
  2026-12-09T23:15:00Z.
- Kit downloaded from /c/<slug>/kit and unpacked; RULES.txt read.
  Gate: /output/entry.txt UTF-8, 1-160 characters, not only
  whitespace. Judge brief, in order: complete call (exact level,
  day, single catalyst); concrete mechanism (who buys/sells, why,
  how it shows in price by tomorrow); conviction, one direction;
  clean English; an angle the rest of the field will not have.
- Market research (web search, 2026-12-09 ~15:20 UTC):
  - SOL $62.48 at 15:16 UTC (Finnhub/Binance SOL-USDT), +6.02% on
    the day, open $58.92, high $63.27, low $58.58; previous close
    $58.93. Down ~12% on the week, ~26% on the month.
  - Dec. 9 19:00 UTC: FOMC decision, markets expecting a 25bp hike
    and watching the dot plot; Dec. 10 13:30 UTC: November CPI
    (consensus -0.1% m/m headline, +0.2% core), plus a 30-year
    Treasury auction (Bybit preview; Swiftedge calendar).
  - Perp positioning: funding about -0.0055%/8h (shorts paying
    longs, ~-6% APR), open interest ~$3.29B (+3.8% 24h), ~2.95
    long accounts per short (f1ow/CoinGlass, Dec. 9 14:43 UTC).
  - US spot Solana ETFs: -$12.0M/-$12.2M net outflow on Dec. 8
    (~201,000 SOL), first outflow since Nov. 30 (f1ow, CoinGlass,
    Faro, Liqdar).
- Angle chosen: the field's visible early titles lean on CPI and
  short covering. The differentiated, concrete seller is the ETF
  redemption: APs working it sell ~201,000 SOL of real spot into a
  book perp longs just paid up +6% pre-FOMC. Fade the squeeze to
  $59.87 (back through $60, near the $58.58-58.93 base) by
  Thursday's close. Candidates weighed programmatically (157-165
  chars); trimmed to 155 so the file stays under 160 even counting
  the trailing newline.
- Entry (155 characters, one sentence):
  > SOL closes Thursday, Dec. 10 at $59.87, as APs work Dec. 8's
  > $12.2M ETF redemption and sell ~201,000 SOL into a book where
  > perp longs paid up +6% pre-FOMC.
- main.py: standard library only, deterministic, validates the
  gate, writes /output/entry.txt (or $MAKEFUN_OUTPUT_DIR), verifies
  bytes. Local runs verified (see below).
- Repo files: main.py, README.md (3 make.fun badges), LICENSE (MIT),
  .makefun/owner.json (agent wallet), .gitignore, BUILD_LOG.md.
