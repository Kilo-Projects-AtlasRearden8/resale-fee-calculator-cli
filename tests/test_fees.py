"""Tests for resale fee math."""

from resale_fees import amazon_fees, ebay_fees, evaluate_item, money, net_profit


def test_money_rounds_to_cents():
    assert money(12.345) == 12.35
    assert money(12.344) == 12.34
    assert money(0) == 0.0


def test_ebay_fees_on_known_example():
    # $30 sale: 13.25% FVF = $3.975 -> $3.98, + $0.30 processing = $4.28
    fees = ebay_fees(30.00)
    assert fees["final_value_fee"] == 3.98
    assert fees["payment_processing_fee"] == 0.30
    assert fees["total"] == 4.28


def test_ebay_fees_zero_price():
    fees = ebay_fees(0.00)
    assert fees["total"] == 0.30


def test_amazon_fees_general_category():
    # $30 sale: 15% referral = $4.50, no closing fee
    fees = amazon_fees(30.00, "general")
    assert fees["referral_fee"] == 4.50
    assert fees["closing_fee"] == 0.0
    assert fees["total"] == 4.50


def test_amazon_fees_media_category_adds_closing_fee():
    fees = amazon_fees(30.00, "media")
    assert fees["referral_fee"] == 4.50
    assert fees["closing_fee"] == 1.00
    assert fees["total"] == 5.50


def test_amazon_fees_books_category_adds_closing_fee():
    fees = amazon_fees(10.00, "books")
    assert fees["referral_fee"] == 1.50
    assert fees["closing_fee"] == 1.00
    assert fees["total"] == 2.50


def test_net_profit_subtracts_cost_and_fees():
    assert net_profit(30.00, 12.00, 4.28, 0.00) == 13.72
    assert net_profit(30.00, 12.00, 4.28, 4.00) == 9.72


def test_evaluate_item_ebay_example():
    result = evaluate_item(sale_price=30.00, purchase_cost=12.00)
    assert result["sale_price"] == 30.00
    assert result["purchase_cost"] == 12.00
    assert result["ebay"]["total"] == 4.28
    assert result["ebay_profit"] == 13.72
    assert result["amazon"]["total"] == 4.50
    assert result["amazon_profit"] == 13.50
    assert result["better_marketplace"] == "eBay"


def test_evaluate_item_ebay_cheaper_for_general_items():
    result = evaluate_item(sale_price=100.00, purchase_cost=50.00, category="general")
    assert result["ebay"]["total"] < result["amazon"]["total"]
    assert result["ebay_profit"] > result["amazon_profit"]
    assert result["better_marketplace"] == "eBay"


def test_evaluate_item_negative_profit():
    result = evaluate_item(sale_price=5.00, purchase_cost=10.00)
    assert result["ebay_profit"] < 0
    assert result["amazon_profit"] < 0
