
"""
Purpose:
Tests the connection between Python and Neon PostgreSQL.

Uses the DATABASE_URL stored in .env.neon.
Does not modify any database records.
"""

import os
import psycopg2

from dotenv import load_dotenv


# Load Neon credentials
BASE_DIR = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

load_dotenv(
    os.path.join(BASE_DIR, ".env.neon")
)


# Read connection URL
database_url = os.getenv("DATABASE_URL")


if not database_url:
    print("Neon DATABASE_URL not found.")
    raise SystemExit(1)


# Connect to Neon
connection = None

try:

    connection = psycopg2.connect(database_url)

    cursor = connection.cursor()

    cursor.execute(
        "SELECT current_database(), current_user;"
    )

    database_info = cursor.fetchone()

    print("\nNeon connection successful!")
    print("Database:", database_info[0])
    print("User:", database_info[1])

    cursor.close()

except psycopg2.Error as error:

    print("\nNeon connection failed.")
    print(error)

finally:

    if connection is not None:
        connection.close()
