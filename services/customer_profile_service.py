
"""
Purpose:
Automates customer profile creation and updates.

Fetches customer metrics, calculates RFM scores,
and inserts or updates customer profiles in PostgreSQL.
"""

from database.connection import get_connection
from database.queries import UPSERT_CUSTOMER_PROFILE_QUERY

from services.purchase_service import (
    fetch_customer_profile_metrics
)

from services.rfm_service import (
    calculate_rfm_scores
)


def update_customer_profiles():
    """
    Updates all customer profiles using the latest
    purchase records and recalculated RFM scores.
    """

    # 1. Fetch customer metrics
    metrics_result = fetch_customer_profile_metrics()

    if not metrics_result["success"]:
        return {
            "success": False,
            "updated_count": 0,
            "errors": metrics_result["errors"]
        }

    records = metrics_result["records"]

    if not records:
        return {
            "success": True,
            "updated_count": 0,
            "message": "No customer records found.",
            "errors": []
        }

    # 2. Calculate RFM scores
    try:
        customer_profiles = calculate_rfm_scores(records)

    except Exception as error:
        return {
            "success": False,
            "updated_count": 0,
            "errors": [str(error)]
        }

    # 3. Prepare database connection
    connection = get_connection()

    if connection is None:
        return {
            "success": False,
            "updated_count": 0,
            "errors": ["Database connection failed."]
        }

    cursor = None

    try:
        cursor = connection.cursor()

        # 4. Prepare customer profile values
        profile_values = []

        for profile in customer_profiles:

            values = (
                profile["survey_response_id"],
                profile["purchase_records"],
                profile["total_quantity"],
                profile["total_purchase_value"],
                profile["avg_purchase_value"],
                profile["distinct_purchase_dates"],
                profile["purchase_type"],
                profile["rfm_recency"],
                profile["rfm_frequency"],
                profile["rfm_monetary"],
                profile["r_score"],
                profile["f_score"],
                profile["m_score"],
                profile["rfm_score"],
                profile["rfm_segment"],
                profile["rfm_reference_date"]
            )

            profile_values.append(values)

        # 5. Insert or update customer profiles
        cursor.executemany(
            UPSERT_CUSTOMER_PROFILE_QUERY,
            profile_values
        )

        connection.commit()

        return {
            "success": True,
            "updated_count": len(profile_values),
            "message": "Customer profiles updated successfully.",
            "errors": []
        }

    except Exception as error:

        connection.rollback()

        return {
            "success": False,
            "updated_count": 0,
            "errors": [str(error)]
        }

    finally:

        if cursor is not None:
            cursor.close()

        connection.close()
