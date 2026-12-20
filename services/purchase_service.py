
"""
Purpose:
Manages incoming purchase data.

Combines data cleaning, validation, database insertion,
and purchase record retrieval operations.
"""

from services.data_cleaning import clean_purchase_data
from services.data_validation import validate_purchase_data

from database.connection import get_connection

from database.queries import (
    INSERT_PURCHASE_QUERY,
    FETCH_PURCHASES_QUERY,
    FETCH_CUSTOMER_IDS_QUERY,
    FETCH_CUSTOMER_PROFILE_METRICS_QUERY
)


# 1. Prepare Purchase Data
def prepare_purchase_data(data):

    # Step 1: Clean incoming data
    cleaned_data = clean_purchase_data(data)

    # Step 2: Validate cleaned data
    validation_result = validate_purchase_data(cleaned_data)

    return validation_result


# 2. Insert Purchase Record
def insert_purchase(data):

    # Step 1: Clean and validate data
    result = prepare_purchase_data(data)

    if not result["is_valid"]:
        return {
            "success": False,
            "errors": result["errors"]
        }

    cleaned_data = result["data"]

    # Step 2: Connect to PostgreSQL
    connection = get_connection()

    if connection is None:
        return {
            "success": False,
            "errors": ["Database connection failed."]
        }

    cursor = None

    try:
        cursor = connection.cursor()

        # Step 3: Insert purchase record
        cursor.execute(
            INSERT_PURCHASE_QUERY,
            (
                cleaned_data["Order Date"],
                cleaned_data["Purchase Price Per Unit"],
                cleaned_data["Quantity"],
                cleaned_data.get("Shipping Address State"),
                cleaned_data.get("Title"),
                cleaned_data.get("ASIN/ISBN (Product Code)"),
                cleaned_data.get("Category"),
                cleaned_data["Survey ResponseID"],
                cleaned_data["Purchase Value"],
                "UI_ENTRY"
            )
        )

        # Step 4: Get the new record ID
        record_id = cursor.fetchone()[0]

        # Step 5: Commit transaction
        connection.commit()

        return {
            "success": True,
            "record_id": record_id,
            "message": "Purchase inserted successfully."
        }

    except Exception as error:
        connection.rollback()

        return {
            "success": False,
            "errors": [str(error)]
        }

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()



# 3. Fetch Purchase Records with Pagination
def fetch_purchase_records(limit=100, offset=0):
    """
    Purpose:
    Fetches purchase records from PostgreSQL in smaller batches.

    LIMIT controls the number of records retrieved.
    OFFSET controls how many records are skipped.
    """

    connection = get_connection()

    if connection is None:
        return {
            "success": False,
            "records": [],
            "errors": ["Database connection failed."]
        }

    cursor = None

    try:
        cursor = connection.cursor()

        # Execute query with pagination parameters
        cursor.execute(
            FETCH_PURCHASES_QUERY,
            (limit, offset)
        )

        records = cursor.fetchall()

        columns = [
            description[0]
            for description in cursor.description
        ]

        purchase_records = [
            dict(zip(columns, record))
            for record in records
        ]

        return {
            "success": True,
            "records": purchase_records,
            "errors": []
        }

    except Exception as error:

        return {
            "success": False,
            "records": [],
            "errors": [str(error)]
        }

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()

def fetch_customer_ids():
    """
    Purpose:
    Fetches existing customer IDs from the purchase table.

    These IDs will be used in the Streamlit app
    to let users select an existing customer.
    """

    connection = get_connection()

    if connection is None:
        return {
            "success": False,
            "customer_ids": [],
            "errors": ["Database connection failed."]
        }

    cursor = None

    try:
        cursor = connection.cursor()
        cursor.execute(FETCH_CUSTOMER_IDS_QUERY)

        rows = cursor.fetchall()

        customer_ids = [row[0] for row in rows]

        return {
            "success": True,
            "customer_ids": customer_ids,
            "errors": []
        }

    except Exception as error:
        return {
            "success": False,
            "customer_ids": [],
            "errors": [str(error)]
        }

    finally:
        if cursor is not None:
            cursor.close()
        connection.close()


def fetch_customer_profile_metrics():
    """
    Purpose:
    Fetches aggregated purchase metrics for all customers.

    These metrics will be used to calculate customer profiles
    and RFM scores automatically.
    """

    connection = get_connection()

    if connection is None:
        return {
            "success": False,
            "records": [],
            "errors": ["Database connection failed."]
        }

    cursor = None

    try:
        cursor = connection.cursor()

        cursor.execute(
            FETCH_CUSTOMER_PROFILE_METRICS_QUERY
        )

        rows = cursor.fetchall()

        columns = [
            description[0]
            for description in cursor.description
        ]

        records = [
            dict(zip(columns, row))
            for row in rows
        ]

        return {
            "success": True,
            "records": records,
            "errors": []
        }

    except Exception as error:
        return {
            "success": False,
            "records": [],
            "errors": [str(error)]
        }

    finally:
        if cursor is not None:
            cursor.close()

        connection.close()
