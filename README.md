# DAT.co Indicator Dashboard

This project is a web dashboard for a DAT.co-related indicator:

- **Indicator:** MicroStrategy (MSTR) Premium to NAV (estimated)

## Formula

`Premium to NAV (%) = ((MSTR_close / NAV_per_share) - 1) * 100`

`NAV_per_share = (BTC_price * BTC_holdings) / shares_outstanding`

## Data sources

- MSTR close price (daily): https://query1.finance.yahoo.com/v8/finance/chart/MSTR?range=10y&interval=1d
- BTC price (daily): https://query1.finance.yahoo.com/v8/finance/chart/BTC-USD?range=10y&interval=1d
- BTC holdings reference (manual snapshot): https://bitcointreasuries.net/

## Run locally

1. Generate dataset:

```bash
python3 scripts/fetch_data.py
```

2. Start a static server from project root:

```bash
python3 -m http.server 8000
```

3. Open http://localhost:8000

## Deploy (Vercel)

- Import this folder into Vercel.
- Framework preset: `Other`.
- No build command needed.
- Output directory: `.`

Before deploying, run `python3 scripts/fetch_data.py` to refresh data.
