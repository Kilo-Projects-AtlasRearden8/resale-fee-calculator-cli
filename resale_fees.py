"""Resale fee calculator core.

Computes eBay and Amazon fees plus net profit for resale items.
All rates are illustrative defaults; verify current rates before listing.
"""

from __future__ import annotations

EBAY_FINAL_VALUE_RATE = 0.1325
EBAY_PAYMENT_PROCESSING_FEE = 0.30

AMAZON_REFERRAL_RATE = 0.15
AMAZON_MEDIA_CLOSING_FEE = 1.00


def money(value: float) -> float:
    """Round a monetary value to two decimal places."""
    return round(float(value) + 0.0, 2)


def ebay_fees(sale_price: float) -> dict:
    """Return eBay fees for an item sold at sale_price."""
    sale_price = float(sale_price)
    final_value_fee = money(sale_price * EBAY_FINAL_VALUE_RATE)
    total = money(final_value_fee + EBAY_PAYMENT_PROCESSING_FEE)
    return {
        "final_value_fee": final_value_fee,
        "payment_processing_fee": EBAY_PAYMENT_PROCESSING_FEE,
        "total": total,
    }


def amazon_fees(sale_price: float, category: str = "general") -> dict:
    """Return Amazon fees for an item sold at sale_price."""
    sale_price = float(sale_price)
    referral_fee = money(sale_price * AMAZON_REFERRAL_RATE)
    closing_fee = AMAZON_MEDIA_CLOSING_FEE if category.lower() in ("media", "books") else 0.0
    total = money(referral_fee + closing_fee)
    return {
        "referral_fee": referral_fee,
        "closing_fee": closing_fee,
        "total": total,
    }


def net_profit(sale_price: float, purchase_cost: float, fees: float, shipping_cost: float = 0.0) -> float:
    """Return net profit after costs and fees."""
    return money(float(sale_price) - float(purchase_cost) - float(fees) - float(shipping_cost))


def evaluate_item(sale_price: float, purchase_cost: float, category: str = "general", shipping_cost: float = 0.0) -> dict:
    """Compute eBay and Amazon fees and profits for one item."""
    sale_price = float(sale_price)
    purchase_cost = float(purchase_cost)
    shipping_cost = float(shipping_cost)

    ebay = ebay_fees(sale_price)
    amazon = amazon_fees(sale_price, category)

    ebay_profit = net_profit(sale_price, purchase_cost, ebay["total"], shipping_cost)
    amazon_profit = net_profit(sale_price, purchase_cost, amazon["total"], shipping_cost)

    return {
        "sale_price": money(sale_price),
        "purchase_cost": money(purchase_cost),
        "shipping_cost": money(shipping_cost),
        "category": category,
        "ebay": ebay,
        "amazon": amazon,
        "ebay_profit": ebay_profit,
        "amazon_profit": amazon_profit,
        "better_marketplace": "eBay" if ebay_profit >= amazon_profit else "Amazon",
    }
