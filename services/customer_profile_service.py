
"""
Purpose:
Refresh customer profiles and RFM scores directly inside PostgreSQL.
"""

from database.connection import get_connection


def update_customer_profiles():
    """
    Runs the PostgreSQL RFM refresh function.

    All aggregation, ranking, scoring and profile updates
    happen inside PostgreSQL.
    """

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

        cursor.execute(
            "SELECT public.refresh_customer_profiles();"
        )

        updated_count = cursor.fetchone()[0]

        connection.commit()

        return {
            "success": True,
            "updated_count": updated_count,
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
