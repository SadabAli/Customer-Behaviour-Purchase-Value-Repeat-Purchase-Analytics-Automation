
"""
Purpose:
Tests customer profile updates using a mock database.

Verifies that customer metrics are scored and
prepared for database insertion without modifying
the actual PostgreSQL database.
"""

from unittest.mock import MagicMock, patch

from services.customer_profile_service import (
    update_customer_profiles
)


def test_update_customer_profiles():

    sample_records = [
        {
            "survey_response_id": "TEST001",
            "purchase_records": 10,
            "total_quantity": 12,
            "total_purchase_value": 500,
            "avg_purchase_value": 50,
            "distinct_purchase_dates": 8,
            "purchase_type": "Multiple-date Purchaser",
            "rfm_recency": 10,
            "rfm_frequency": 10,
            "rfm_monetary": 500,
            "rfm_reference_date": "2026-12-22"
        },
        {
            "survey_response_id": "TEST002",
            "purchase_records": 5,
            "total_quantity": 6,
            "total_purchase_value": 250,
            "avg_purchase_value": 50,
            "distinct_purchase_dates": 4,
            "purchase_type": "Multiple-date Purchaser",
            "rfm_recency": 30,
            "rfm_frequency": 5,
            "rfm_monetary": 250,
            "rfm_reference_date": "2026-12-22"
        },
        {
            "survey_response_id": "TEST003",
            "purchase_records": 2,
            "total_quantity": 2,
            "total_purchase_value": 100,
            "avg_purchase_value": 50,
            "distinct_purchase_dates": 1,
            "purchase_type": "Single-date Purchaser",
            "rfm_recency": 60,
            "rfm_frequency": 2,
            "rfm_monetary": 100,
            "rfm_reference_date": "2026-12-22"
        }
    ]

    mock_connection = MagicMock()
    mock_cursor = MagicMock()

    mock_connection.cursor.return_value = mock_cursor

    with patch(
        "services.customer_profile_service.fetch_customer_profile_metrics",
        return_value={
            "success": True,
            "records": sample_records,
            "errors": []
        }
    ), patch(
        "services.customer_profile_service.get_connection",
        return_value=mock_connection
    ):

        result = update_customer_profiles()

    assert result["success"] is True
    assert result["updated_count"] == 3

    mock_cursor.executemany.assert_called_once()
    mock_connection.commit.assert_called_once()
    mock_connection.close.assert_called_once()

    print("\nCustomer profile update test passed.")
    print("Profiles prepared:", result["updated_count"])
