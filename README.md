# Resale Fee Calculator CLI

A local-first Python command-line tool that calculates eBay and Amazon fees
and net profit for resale items from CSV inputs. Results are saved to local
JSON storage and printed as per-item reports. No accounts, no API keys, no
network access — everything stays on your machine.

Built as part of the small-business and author tooling line from
**Asdale Dynamics, LLC** (Indiana, formed Oct 2026), beginner-friendly
practical tools for resellers, authors, and small sellers.

## What it does

- Reads a CSV of resale items (purchase cost, sale price, category, shipping).
- Computes eBay fees (final value fee + payment processing) per item.
- Computes Amazon fees (referral fee + media/book closing fee) per item.
- Computes net profit on each marketplace and flags the better choice.
- Appends every result to a local JSON store for your records.
- Prints an easy-to-read per-item report for each item.

## Usage

Create a CSV file named `items.csv`:

```csv
item,purchase_cost,sale_price,category,shipping_cost
vintage camera,12.00,30.00,general,0.00
paperback book,2.00,10.00,books,3.00
```

Run the calculator:

```bash
python3 cli.py calculate items.csv
```

View saved reports from local storage:

```bash
python3 cli.py report
```

Use a different storage file:

```bash
python3 cli.py calculate items.csv --store my_resale_store.json
python3 cli.py report --store my_resale_store.json
```

### Example output

```
Item: vintage camera
  Sale price:      $30.00
  Purchase cost:   $12.00
  Shipping cost:   $0.00
  Category:        general
  eBay fees:       $4.28  (FVF $3.98 + processing $0.30)
  eBay profit:     $13.72
  Amazon fees:     $4.50  (referral $4.50 + closing $0.00)
  Amazon profit:   $13.50
  Best choice:     eBay
--------------------------------------------------
Saved 1 report(s) to local storage: .resale_fees_store.json
```

## CSV format

| Column | Required | Notes |
|---|---|---|
| item | Yes | Item name shown in reports |
| purchase_cost | Yes | What you paid for the item |
| sale_price | Yes | What you plan to list it for |
| category | No | `general`, `media`, or `books`; media/books add Amazon closing fee |
| shipping_cost | No | Shipping you pay out of sale proceeds |

## Rates (defaults)

These are illustrative defaults; verify current rates before listing:

- eBay: 13.25% final value fee + $0.30 payment processing per order
- Amazon: 15% referral fee + $1.00 closing fee for media/books categories

Edit `resale_fees.py` to adjust the constants if your category or marketplace rates differ.

## Running tests

```bash
python3 -m pytest
```

Tests cover fee math, profit math, rounding, and the CLI calculate/report roundtrip.
They run offline with no network access.

## Project files

- `cli.py` — command-line interface
- `resale_fees.py` — fee and profit calculation engine
- `tests/test_fees.py` — fee math tests
- `tests/test_cli.py` — CLI end-to-end tests
- `idea.md` — product idea record
- `LICENSE` — MIT License
- `.resale_fees_store.json` — local JSON storage (created on first run)

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.

## About

Credit: **Asdale Dynamics, LLC** — beginner-friendly AI education, books, guides,
and practical open-source tools. Dylan Asdale is a registered nurse turned AI
author and founder of Asdale Dynamics, LLC (Indiana, formed Oct 2026). His book
_The Massive AI Manual_ and hub site explain AI "like a friend would": plain
English, step by step, never condescending.

Local-first, no keys, no secrets, no personal data.
