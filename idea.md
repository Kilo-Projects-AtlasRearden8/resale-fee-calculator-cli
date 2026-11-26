Problem: Resellers buying items to flip on eBay and Amazon can't quickly see net profit per item because platform fees vary by category and item price. Example: a $30 vintage camera bought for $12 on eBay incurs ~13.25% final value fee plus ~$0.30 per-order payment processing, while Amazon charges ~15% referral + ~$1.00 closing fee for media — by hand the math takes minutes and leads to underpriced listings that lose money.
Who: Part-time eBay/Amazon resellers and small used-book/media sellers who list a handful of items weekly from CSV exports.
Today: They open calculator sites per marketplace, copy prices one at a time, and write totals in spreadsheets; errors slip in and slow listings.
Alternatives: (1) eBay's official fee calculator covers only eBay and needs manual entry per item; (2) Amazon's revenue calculator covers only Amazon and requires sign-in. Neither reads a CSV, neither stores item history locally, neither produces per-item profit reports.
Why this wins: One local CLI reads a CSV of items, computes eBay and Amazon fees side by side per item, saves results to local JSON, and prints per-item profit reports — no accounts, no keys, no network.
VERDICT: BUILD
