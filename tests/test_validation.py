
"""
Purpose:
Tests the data validation functions.

Checks whether valid purchase data is accepted
and invalid purchase data is rejected.
"""

from services.data_validation import validate_purchase_data


# Test 1: Valid purchase data
def test_valid_purchase():

    data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": 500,
        "Quantity": 2,
        "Survey ResponseID": "USER1001"
    }

    result = validate_purchase_data(data)

    assert result["is_valid"] is True
    assert result["data"]["Purchase Value"] == 1000


# Test 2: Invalid quantity
def test_invalid_quantity():

    data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": 500,
        "Quantity": -2,
        "Survey ResponseID": "USER1001"
    }

    result = validate_purchase_data(data)

    assert result["is_valid"] is False


# Test 3: Invalid unit price
def test_invalid_price():

    data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": 0,
        "Quantity": 2,
        "Survey ResponseID": "USER1001"
    }

    result = validate_purchase_data(data)

    assert result["is_valid"] is False


# Test 4: Missing customer ID
def test_missing_response_id():

    data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": 500,
        "Quantity": 2,
        "Survey ResponseID": ""
    }

    result = validate_purchase_data(data)

    assert result["is_valid"] is False


# Test 5: Invalid date
def test_invalid_date():

    data = {
        "Order Date": "20-12-2026",
        "Purchase Price Per Unit": 500,
        "Quantity": 2,
        "Survey ResponseID": "USER1001"
    }

    result = validate_purchase_data(data)

    assert result["is_valid"] is False


# Test 6: Incorrect purchase value
def test_incorrect_purchase_value():

    data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": 500,
        "Quantity": 2,
        "Survey ResponseID": "USER1001",
        "Purchase Value": 900
    }

    result = validate_purchase_data(data)

    assert result["is_valid"] is False
