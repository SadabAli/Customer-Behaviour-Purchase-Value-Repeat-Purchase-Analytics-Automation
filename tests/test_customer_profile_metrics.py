
"""
Purpose:
Tests whether customer purchase metrics
are retrieved correctly from PostgreSQL.
"""

from services.purchase_service import (
    fetch_customer_profile_metrics
)


def test_fetch_customer_profile_metrics():

    result = fetch_customer_profile_metrics()

    assert result["success"] is True
    assert isinstance(result["records"], list)
    assert len(result["records"]) > 0

    first_customer = result["records"][0]

    expected_columns = [
        "survey_response_id",
        "purchase_records",
        "total_quantity",
        "total_purchase_value",
        "avg_purchase_value",
        "distinct_purchase_dates",
        "purchase_type",
        "rfm_recency",
        "rfm_frequency",
        "rfm_monetary",
        "rfm_reference_date"
    ]

    for column in expected_columns:
        assert column in first_customer

    print(
        "Total customer profiles:",
        len(result["records"])
    )

    print(
        "First customer metrics:",
        first_customer
    )
