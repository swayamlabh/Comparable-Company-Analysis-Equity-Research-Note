#!/usr/bin/env python3
"""Validate trading-comps calculations for the AFH analysis."""

from __future__ import annotations

import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COMPS_FILE = ROOT / "data" / "trading_comps.csv"
SUMMARY_TICKERS = {"MEDIAN", "MEAN"}
TOLERANCE = Decimal("0.01")


def money(value: str) -> Decimal:
    return Decimal(value)


def rounded(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def validate_row(row: dict[str, str]) -> list[str]:
    errors: list[str] = []
    ticker = row["ticker"]

    if ticker in SUMMARY_TICKERS:
        return errors

    share_price = money(row["share_price"])
    shares = money(row["shares_outstanding_m"])
    market_cap = money(row["market_cap_m"])
    total_debt = money(row["total_debt_m"])
    cash = money(row["cash_m"])
    enterprise_value = money(row["enterprise_value_m"])
    revenue = money(row["forward_revenue_m"])
    ebitda = money(row["forward_ebitda_m"])
    net_income = money(row["forward_net_income_m"])

    expected_market_cap = rounded(share_price * shares)
    expected_enterprise_value = rounded(market_cap + total_debt - cash)
    expected_ev_revenue = rounded(enterprise_value / revenue)
    expected_ev_ebitda = rounded(enterprise_value / ebitda)
    expected_pe = rounded(market_cap / net_income)

    checks = {
        "market_cap_m": (market_cap, expected_market_cap),
        "enterprise_value_m": (enterprise_value, expected_enterprise_value),
        "ev_revenue": (money(row["ev_revenue"]), expected_ev_revenue),
        "ev_ebitda": (money(row["ev_ebitda"]), expected_ev_ebitda),
        "pe": (money(row["pe"]), expected_pe),
    }

    for field, (actual, expected) in checks.items():
        if abs(actual - expected) > TOLERANCE:
            errors.append(f"{ticker} {field}: expected {expected}, found {actual}")

    return errors


def main() -> int:
    with COMPS_FILE.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    errors: list[str] = []
    for row in rows:
        errors.extend(validate_row(row))

    if errors:
        print("Trading-comps validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validated {len(rows)} trading-comps rows from {COMPS_FILE.relative_to(ROOT)}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
