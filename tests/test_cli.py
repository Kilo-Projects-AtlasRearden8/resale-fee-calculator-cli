"""Tests for the CLI end-to-end flow."""

import csv
import json
import os

from cli import cmd_calculate, cmd_report, read_items


def test_read_items(tmp_path):
    csv_path = tmp_path / "items.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["item", "purchase_cost", "sale_price", "category", "shipping_cost"])
        writer.writeheader()
        writer.writerow({"item": "camera", "purchase_cost": "12.00", "sale_price": "30.00", "category": "general", "shipping_cost": "0.00"})
        writer.writerow({"item": "book", "purchase_cost": "2.00", "sale_price": "10.00", "category": "books", "shipping_cost": "3.00"})

    items = read_items(str(csv_path))
    assert len(items) == 2
    assert items[0]["item"] == "camera"
    assert items[1]["category"] == "books"


def test_calculate_and_report_roundtrip(tmp_path, capsys):
    csv_path = tmp_path / "items.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=["item", "purchase_cost", "sale_price", "category", "shipping_cost"])
        writer.writeheader()
        writer.writerow({"item": "camera", "purchase_cost": "12.00", "sale_price": "30.00", "category": "general", "shipping_cost": "0.00"})

    store_path = tmp_path / "store.json"

    class Args:
        csv = str(csv_path)
        store = str(store_path)

    assert cmd_calculate(Args()) == 0
    assert os.path.exists(store_path)

    with open(store_path, encoding="utf-8") as fh:
        store = json.load(fh)
    assert len(store) == 1
    assert store[0]["item"] == "camera"
    assert store[0]["result"]["ebay_profit"] == 13.72

    out = capsys.readouterr().out
    assert "Item: camera" in out
    assert "$13.72" in out

    class ReportArgs:
        store = str(store_path)

    assert cmd_report(ReportArgs()) == 0
    out2 = capsys.readouterr().out
    assert "Item: camera" in out2


def test_report_empty_store(tmp_path, capsys):
    store_path = tmp_path / "empty.json"

    class Args:
        store = str(store_path)

    assert cmd_report(Args()) == 0
    out = capsys.readouterr().out
    assert "No saved reports" in out
