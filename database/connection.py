
"""
Purpose:
Manages connections to local PostgreSQL and Neon PostgreSQL.
Supports local .env and Streamlit Cloud secrets.
Displays active database information for debugging.
"""

import os
import psycopg2
import streamlit as st
from dotenv import load_dotenv


# --------------------------------------------------
# Project Configuration
# --------------------------------------------------

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load local environment variables
load_dotenv(os.path.join(BASE_DIR, ".env"))


# --------------------------------------------------
# Database Connection
# --------------------------------------------------

def get_connection():

    connection = None

    try:
        # Step 1: Check Streamlit secrets
        try:
            database_url = st.secrets.get("DATABASE_URL")
        except Exception:
            database_url = None

        # Step 2: Check environment variables
        if not database_url:
            database_url = os.getenv("DATABASE_URL")

        # Step 3: Connect to Neon or local PostgreSQL
        if database_url:

            connection = psycopg2.connect(
                database_url,
                sslmode="require",
                connect_timeout=15
            )

            connection_type = "Neon PostgreSQL"

        else:

            connection = psycopg2.connect(
                host=os.getenv("DB_HOST"),
                port=os.getenv("DB_PORT"),
                database=os.getenv("DB_NAME"),
                user=os.getenv("DB_USER"),
                password=os.getenv("DB_PASSWORD"),
                connect_timeout=15
            )

            connection_type = "Local PostgreSQL"

        # Step 4: Display active database information
        print("\n========== DATABASE CONNECTION ==========")
        print(f"Connection Type : {connection_type}")
        print(f"Database Name   : {connection.info.dbname}")
        print(f"Host            : {connection.info.host}")
        print(f"Port            : {connection.info.port}")
        print("Connection      : Successful")
        print("=========================================\n")

        return connection

    except Exception as error:

        print("\n========== DATABASE ERROR ==========")
        print(f"Connection failed: {error}")
        print("===================================\n")

        if connection is not None:
            connection.close()

        return None
