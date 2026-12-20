
"""
Purpose:
Manages the connection between the Python application
and the PostgreSQL database using credentials from .env.
"""

import os
import psycopg2
from dotenv import load_dotenv

# Load environment variables from the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load_dotenv(os.path.join(BASE_DIR, ".env"))


def get_connection():
    try:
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
