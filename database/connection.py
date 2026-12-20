
"""
Purpose:
Manages connections to local PostgreSQL and Neon PostgreSQL.
"""

import os
import psycopg2
from dotenv import load_dotenv

# Project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load local environment variables
load_dotenv(os.path.join(BASE_DIR, ".env"))


def get_connection():
    try:
        # Check for Neon connection URL first
        database_url = os.getenv("DATABASE_URL")

        if database_url:
            connection = psycopg2.connect(
                database_url,
                sslmode="require"
            )

        else:
            # Local PostgreSQL connection
            connection = psycopg2.connect(
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT"),
                database=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD")
            )

        return connection

    except psycopg2.Error as error:
        print(f"Database connection failed: {error}")
        return None
