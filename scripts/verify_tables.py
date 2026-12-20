
"""
Purpose:
Checks the column names and data types of the
amazon_purchases and customer_profiles tables.

Ensures the database structure is correct before
building the automation features.
"""

from database.connection import get_connection


def verify_table_structure():

    connection = get_connection()

    if connection is None:
        print("Database connection failed.")
        return

    try:
        cursor = connection.cursor()

        tables = [
            "amazon_purchases",
            "customer_profiles"
        ]

        for table in tables:

            print(f"\n{'=' * 60}")
            print(f"TABLE: {table}")
            print("=" * 60)

            cursor.execute("""
                SELECT
                    column_name,
                    data_type,
                    is_nullable
                FROM information_schema.columns
                WHERE table_schema = 'public'
                AND table_name = %s
                ORDER BY ordinal_position;
            """, (table,))

            columns = cursor.fetchall()

            for column in columns:
                print(
                    f"Column: {column[0]:35} "
                    f"Type: {column[1]:15} "
                    f"Nullable: {column[2]}"
                )

        cursor.close()

    except Exception as error:
        print(f"Verification failed: {error}")

    finally:
        connection.close()


if __name__ == "__main__":
    verify_table_structure()
