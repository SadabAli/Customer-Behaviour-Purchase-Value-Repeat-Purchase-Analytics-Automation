
"""
Purpose:
Tests the actual connection between Python and PostgreSQL.

Inserts one temporary UI_ENTRY purchase, verifies it,
and deletes only that test record afterward.
"""

import uuid

from services.purchase_service import insert_purchase
from database.connection import get_connection


def test_actual_database_insertion():

    # Generate a unique test account ID
    test_response_id = f"AUTOMATION_TEST_{uuid.uuid4().hex}"

    record_id = None

    purchase_data = {
        "Order Date": "2026-12-20",
        "Purchase Price Per Unit": "500.00",
        "Quantity": "2",
        "Shipping Address State": "Test State",
        "Title": "Automation Integration Test",
        "ASIN/ISBN (Product Code)": "TEST123",
        "Category": "Test Category",
        "Survey ResponseID": test_response_id,
        "Purchase Value": "1000.00"
    }

    try:
        # Step 1: Insert purchase through the service
        result = insert_purchase(purchase_data)

        assert result["success"] is True, result.get("errors")

        record_id = result["record_id"]

        # Step 2: Verify the inserted record
        connection = get_connection()

        assert connection is not None

        try:
            cursor = connection.cursor()

            cursor.execute(
                """
                SELECT "Survey ResponseID", record_source
                FROM amazon_purchases
                WHERE purchase_record_id = %s
                """,
                (record_id,)
            )

            saved_record = cursor.fetchone()

            assert saved_record is not None
            assert saved_record[0] == test_response_id
            assert saved_record[1] == "UI_ENTRY"

        finally:
            cursor.close()
            connection.close()

    finally:
        # Step 3: Delete only the temporary test record
        if record_id is not None:

            cleanup_connection = get_connection()

            if cleanup_connection is None:
                raise RuntimeError(
                    f"Could not clean up test record ID: {record_id}"
                )

            try:
                cleanup_cursor = cleanup_connection.cursor()

                cleanup_cursor.execute(
                    """
                    DELETE FROM amazon_purchases
                    WHERE purchase_record_id = %s
                    AND "Survey ResponseID" = %s
                    AND record_source = 'UI_ENTRY'
                    """,
                    (record_id, test_response_id)
                )

                assert cleanup_cursor.rowcount == 1

                cleanup_connection.commit()

            except Exception:
                cleanup_connection.rollback()
                raise

            finally:
                cleanup_cursor.close()
                cleanup_connection.close()
