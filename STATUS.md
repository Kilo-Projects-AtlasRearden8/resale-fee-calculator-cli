# STATUS

## What was built

A local-first Python CLI that calculates eBay and Amazon fees and net profit
for resale items from CSV inputs, with local JSON storage and per-item
reports. Built for resellers/small sellers; part of the small-business tooling
line from Asdale Dynamics, LLC.

Files:
- `idea.md` — product idea record (VERDICT: BUILD)
- `resale_fees.py` — fee and profit calculation engine
- `cli.py` — command-line interface (`calculate` and `report` commands)
- `tests/test_fees.py` — fee math tests (pytest)
- `tests/test_cli.py` — CLI end-to-end tests (pytest)
- `README.md` — usage instructions with copy-paste commands
- `LICENSE` — MIT License, Copyright (c) 2026 Asdale Dynamics, LLC

## How to run it

Prerequisites: Python 3 (tested with Python 3.13.5). No packages to install;
tests run with pytest if available.

```bash
# Create an items CSV
cat > items.csv <<'EOF'
item,purchase_cost,sale_price,category,shipping_cost
vintage camera,12.00,30.00,general,0.00
paperback book,2.00,10.00,books,3.00
EOF

# Calculate fees and profit, save to local JSON store
python3 cli.py calculate items.csv

# View saved reports from local storage
python3 cli.py report

# Custom storage file
python3 cli.py calculate items.csv --store my_store.json
python3 cli.py report --store my_store.json
```

CSV columns: `item`, `purchase_cost`, `sale_price`, `category` (optional,
`general`/`media`/`books`), `shipping_cost` (optional).

## Verification results

- `python3 -m pytest`: 13 passed, 0 failed (fee math, profit math, rounding,
  CLI calculate/report roundtrip, empty store handling)
- CLI end-to-end run with sample CSV: correct per-item eBay/Amazon fee and
  profit output, report persisted to and loaded from local JSON storage
- No network access, no API keys, no secrets in any file
- Git initialized and committed (root commit `bc1db7c6bb` on `master`);
  nothing pushed, no remote created

## Known gaps

- Fee rates are hardcoded defaults (eBay 13.25% FVF + $0.30 processing;
  Amazon 15% referral + $1.00 media/books closing). Edit the constants in
  `resale_fees.py` when marketplace rates change.
- With current defaults eBay fees are always lower than Amazon; the
  "better marketplace" picker reflects actual computed totals.
- Storage is a single local JSON file; no concurrent-write locking or sync.
- Rates are illustrative — verify current eBay/Amazon rates before listing.
