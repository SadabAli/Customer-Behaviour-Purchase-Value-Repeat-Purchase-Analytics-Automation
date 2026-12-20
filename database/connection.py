
"""
Purpose:
Manages connections to local PostgreSQL and Neon PostgreSQL.
Supports local .env and Streamlit Cloud secrets.
"""

import os
import psycopg2
import streamlit as st
from dotenv import load_dotenv

# Project root directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load local environment variables
load_dotenv(os.path.join(BASE_DIR, ".env"))


def get_connection():
    try:
        # First, check Streamlit Cloud secrets
        try:
            database_url = st.secrets.get("DATABASE_URL")
        except Exception:
            database_url = None

        # If not found, check environment variables
        if not database_url:
            database_url = os.getenv("DATABASE_URL")

        # Connect to Neon PostgreSQL
        if database_url:
            connection = psycopg2.connect(
                database_url,
                sslmode="require"
            )

        # Otherwise, connect to local PostgreSQL
        else:
            connection = psycopg2.connect(
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT"),
                database=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD")
            )

        return connection

    except Exception as error:
        print(f"Database connection failed: {error}")
        return None
