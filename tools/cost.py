"""Total a version's bill of materials at the listed public prices, or at your own.

    python tools/cost.py                         v2 at public listing prices
    python tools/cost.py --version v2 --prices my_prices.csv     your prices (item,unit_usd), never committed

Lines without a price (fasteners, machining quotes, bearings) are listed so nothing is forgotten.
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    ap = argparse.ArgumentParser(description=(__doc__ or "").split("\n")[0])
    ap.add_argument("--version", default="v2")
    ap.add_argument("--prices", help="CSV with item,unit_usd overriding the listed prices")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(ROOT / "versions" / a.version / "bom.csv", encoding="utf-8")))
    own = {}
    if a.prices:
        own = {r["item"]: float(r["unit_usd"]) for r in csv.DictReader(open(a.prices, encoding="utf-8")) if r.get("unit_usd")}
    total, unpriced = 0.0, []
    print(f"{'qty':>5}  {'item':70s} {'unit $':>8} {'line $':>9}")
    for r in rows:
        q = float(r["qty"])
        u = own.get(r["item"], float(r["unit_usd"]) if r["unit_usd"] else None)
        if u is None:
            unpriced.append(r)
            print(f"{q:5.0f}  {r['item'][:70]:70s} {'-':>8} {'-':>9}")
            continue
        total += q * u
        print(f"{q:5.0f}  {r['item'][:70]:70s} {u:8.0f} {q * u:9.0f}")
    print(f"\nTotal of priced lines: ${total:,.0f}   ({len(unpriced)} lines without a price: get quotes or add them to --prices)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
