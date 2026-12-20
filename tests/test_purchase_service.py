
"""
Purpose:
Tests the purchase service integration.

Checks whether incoming purchase data is
cleaned and validated correctly.
"""

from datetime import date
from decimal import Decimal

from services.purchase_service import prepare_purchase_data


def test_prepare_valid_purchase():

    data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": "500.00",
        "Quantity": "2",
        "Shipping Address State": " California ",
        "Title": " Laptop ",
        "ASIN/ISBN (Product Code)": " ABC123 ",
        "Category": " Electronics ",
        "Survey ResponseID": " USER1001 ",
        "Purchase Value": "1000.00"
    }

    result = prepare_purchase_data(data)

    assert result["is_valid"] is True
    assert result["data"]["Order Date"] == date(2026, 12, 20)
    assert result["data"]["Purchase Price Per Unit"] == Decimal("500.00")
    assert result["data"]["Quantity"] == 2
    assert result["data"]["Survey ResponseID"] == "USER1001"


def test_prepare_invalid_purchase():

    data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": "500.00",
        "Quantity": "0",
        "Survey ResponseID": "USER1001",
        "Purchase Value": "0.00"
    }

    result = prepare_purchase_data(data)

    assert result["is_valid"] is False
    assert len(result["errors"]) > 0
    assert result["data"] is None
