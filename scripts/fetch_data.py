#!/usr/bin/env python3
import datetime as dt
import json
import urllib.request

OUTPUT_FILE = "data/indicator.json"

# Assumptions (update when new official numbers are available)
# Source example: https://bitcointreasuries.net/ (MicroStrategy section)
BTC_HOLDINGS = 528185
SHARES_OUTSTANDING = 246_000_000

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
}


def fetch_yahoo_daily_close(symbol: str, range_window: str = "10y"):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range={range_window}&interval=1d"
    req = urllib.request.Request(url, headers=HEADERS)
    with urllib.request.urlopen(req, timeout=60) as res:
        payload = json.loads(res.read().decode("utf-8"))

    result = payload["chart"]["result"][0]
    timestamps = result.get("timestamp", [])
    closes = result["indicators"]["quote"][0].get("close", [])

    out = {}
    for ts, close in zip(timestamps, closes):
        if close is None:
            continue
        d = dt.datetime.utcfromtimestamp(ts).strftime("%Y-%m-%d")
        out[d] = float(close)

    return out


def build_series(mstr, btc):
    dates = sorted(set(mstr.keys()) & set(btc.keys()))
    result = []
    for d in dates:
        mstr_close = mstr[d]
        btc_price = btc[d]
        nav_per_share = (btc_price * BTC_HOLDINGS) / SHARES_OUTSTANDING
        premium_pct = (mstr_close / nav_per_share - 1.0) * 100.0

        result.append(
            {
                "date": d,
                "mstr_close_usd": round(mstr_close, 4),
                "btc_price_usd": round(btc_price, 4),
                "nav_per_share_usd": round(nav_per_share, 4),
                "premium_to_nav_pct": round(premium_pct, 4),
            }
        )

    return result


def main():
    mstr = fetch_yahoo_daily_close("MSTR", "10y")
    btc = fetch_yahoo_daily_close("BTC-USD", "10y")
    series = build_series(mstr, btc)

    payload = {
        "meta": {
            "indicator": "MSTR Premium to NAV (Estimated)",
            "formula": "((MSTR_close / ((BTC_price * BTC_holdings)/shares_outstanding)) - 1) * 100",
            "assumptions": {
                "btc_holdings": BTC_HOLDINGS,
                "shares_outstanding": SHARES_OUTSTANDING,
                "note": "Holdings and shares are fixed snapshot values; refresh manually when numbers change.",
            },
            "generated_at_utc": dt.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
            "sources": [
                "https://query1.finance.yahoo.com/v8/finance/chart/MSTR?range=10y&interval=1d",
                "https://query1.finance.yahoo.com/v8/finance/chart/BTC-USD?range=10y&interval=1d",
            ],
        },
        "data": series,
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    print(f"Saved {len(series)} rows to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
