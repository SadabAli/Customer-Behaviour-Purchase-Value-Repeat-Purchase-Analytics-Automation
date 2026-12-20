
"""
Purpose:
Tests whether Python can successfully connect
to the PostgreSQL database.
"""

from database.connection import get_connection


def test_connection():
    connection = get_connection()

    if connection:
        print("PostgreSQL connection successful!")
        connection.close()
        print("Database connection closed.")
    else:
        print("Unable to connect to PostgreSQL.")


if __name__ == "__main__":
    test_connection()
