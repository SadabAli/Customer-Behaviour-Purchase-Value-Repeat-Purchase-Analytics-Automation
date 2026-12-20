
from database.connection import get_connection

connection = get_connection()

if connection:
    connection.close()
    print("Connection closed successfully.")
else:
    print("Please check your database configuration.")
