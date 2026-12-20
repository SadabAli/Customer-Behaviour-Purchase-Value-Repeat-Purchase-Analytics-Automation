
"""
Purpose:
Tests the data cleaning functions.

Checks whether incoming purchase data is properly
cleaned and standardised.
"""

from datetime import date
from decimal import Decimal

from services.data_cleaning import clean_purchase_data


# Test 1: Remove unnecessary spaces
def test_remove_extra_spaces():

    data = {
        "Shipping Address State": "  California  ",
        "Title": "  Laptop  ",
        "Survey ResponseID": " USER1001 "
    }

    result = clean_purchase_data(data)

    assert result["Shipping Address State"] == "California"
    assert result["Title"] == "Laptop"
    assert result["Survey ResponseID"] == "USER1001"


# Test 2: Convert empty optional fields to None
def test_empty_optional_fields():

    data = {
        "Shipping Address State": " ",
        "Title": "",
        "Category": "  "
    }

    result = clean_purchase_data(data)

    assert result["Shipping Address State"] is None
    assert result["Title"] is None
    assert result["Category"] is None


# Test 3: Convert date string into date object
def test_date_conversion():

    data = {
        "Order Date": "2026-12-20"
    }

    result = clean_purchase_data(data)

    assert result["Order Date"] == date(2026, 12, 20)


# Test 4: Convert numeric values into Decimal
def test_numeric_conversion():

    data = {
        "Purchase Price Per Unit": "500.50",
        "Purchase Value": "1001.00"
    }

    result = clean_purchase_data(data)

    assert result["Purchase Price Per Unit"] == Decimal("500.50")
    assert result["Purchase Value"] == Decimal("1001.00")


# Test 5: Convert valid quantity
def test_quantity_conversion():

    data = {
        "Quantity": "2"
    }

    result = clean_purchase_data(data)

    assert result["Quantity"] == 2
    assert isinstance(result["Quantity"], int)


# Test 6: Original data should remain unchanged
def test_original_data_unchanged():

    data = {
        "Title": "  Laptop  "
    }

    clean_purchase_data(data)

    assert data["Title"] == "  Laptop  "
