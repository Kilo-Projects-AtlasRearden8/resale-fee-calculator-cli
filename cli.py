"""Command-line interface for the resale fee calculator.

Reads resale items from CSV, computes eBay and Amazon fees and profit,
saves results to local JSON storage, and prints per-item reports.
Local-first: no accounts, no API keys, no network access.
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from datetime import datetime, timezone

from resale_fees import evaluate_item

STORE_FILE = ".resale_fees_store.json"


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="resale-fees",
        description="Calculate eBay/Amazon fees and profit for resale items from CSV.",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    calc = sub.add_parser("calculate", help="Read a CSV of items and print per-item fee/profit reports.")
    calc.add_argument("csv", help="Path to CSV file with columns: item, purchase_cost, sale_price[, category, shipping_cost]")
    calc.add_argument("--store", default=STORE_FILE, help=f"Local JSON storage file (default: {STORE_FILE})")

    rep = sub.add_parser("report", help="Print previously saved per-item reports from local JSON storage.")
    rep.add_argument("--store", default=STORE_FILE, help=f"Local JSON storage file (default: {STORE_FILE})")

    return parser.parse_args(argv)


def load_store(path: str) -> list[dict]:
    if not os.path.exists(path):
        return []
    try:
        with open(path, "r", encoding="utf-8") as fh:
            data = json.load(fh)
    except (json.JSONDecodeError, OSError):
        return []
    return data if isinstance(data, list) else []


def save_store(path: str, data: list[dict]) -> None:
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, indent=2)


def read_items(csv_path: str) -> list[dict]:
    items: list[dict] = []
    with open(csv_path, newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        for row in reader:
            items.append(
                {
                    "item": (row.get("item") or "").strip() or "unnamed item",
                    "purchase_cost": float(row.get("purchase_cost") or 0),
                    "sale_price": float(row.get("sale_price") or 0),
                    "category": (row.get("category") or "general").strip() or "general",
                    "shipping_cost": float(row.get("shipping_cost") or 0),
                }
            )
    return items


def format_report(item_name: str, result: dict) -> str:
    lines = [
        f"Item: {item_name}",
        f"  Sale price:      ${result['sale_price']:.2f}",
        f"  Purchase cost:   ${result['purchase_cost']:.2f}",
        f"  Shipping cost:   ${result['shipping_cost']:.2f}",
        f"  Category:        {result['category']}",
        f"  eBay fees:       ${result['ebay']['total']:.2f}  (FVF ${result['ebay']['final_value_fee']:.2f} + processing ${result['ebay']['payment_processing_fee']:.2f})",
        f"  eBay profit:     ${result['ebay_profit']:.2f}",
        f"  Amazon fees:     ${result['amazon']['total']:.2f}  (referral ${result['amazon']['referral_fee']:.2f} + closing ${result['amazon']['closing_fee']:.2f})",
        f"  Amazon profit:   ${result['amazon_profit']:.2f}",
        f"  Best choice:     {result['better_marketplace']}",
    ]
    return "\n".join(lines)


def cmd_calculate(args: argparse.Namespace) -> int:
    items = read_items(args.csv)
    if not items:
        print("No items found in CSV.", file=sys.stderr)
        return 1

    store = load_store(args.store)
    run_time = datetime.now(timezone.utc).isoformat()

    for item in items:
        result = evaluate_item(
            sale_price=item["sale_price"],
            purchase_cost=item["purchase_cost"],
            category=item["category"],
            shipping_cost=item["shipping_cost"],
        )
        print(format_report(item["item"], result))
        print("-" * 50)

        record = {
            "item": item["item"],
            "calculated_at": run_time,
            "input": item,
            "result": result,
        }
        store.append(record)

    save_store(args.store, store)
    print(f"Saved {len(items)} report(s) to local storage: {args.store}")
    return 0


def cmd_report(args: argparse.Namespace) -> int:
    store = load_store(args.store)
    if not store:
        print(f"No saved reports found in {args.store}.")
        return 0

    for record in store:
        print(format_report(record["item"], record["result"]))
        print(f"  Saved: {record.get('calculated_at', 'unknown')}")
        print("-" * 50)

    print(f"{len(store)} report(s) in {args.store}")
    return 0


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    if args.command == "calculate":
        return cmd_calculate(args)
    if args.command == "report":
        return cmd_report(args)
    return 1


if __name__ == "__main__":
    sys.exit(main())
