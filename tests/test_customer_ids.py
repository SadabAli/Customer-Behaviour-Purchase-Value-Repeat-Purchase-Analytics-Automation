"""
Purpose:
Tests whether the application can fetch existing
customer IDs from the PostgreSQL database.
"""

from services.purchase_service import fetch_customer_ids


def test_fetch_customer_ids():
    result = fetch_customer_ids()

    assert result["success"] is True
    assert isinstance(result["customer_ids"], list)

    print(f"Total customer IDs found: {len(result['customer_ids'])}")