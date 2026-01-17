

import mysql.connector
import os

def get_db_connection():
    return mysql.connector.connect(
        host=os.environ.get("DB_HOST"),
        user=os.environ.get("DB_USER"),
        password=os.environ.get("DB_PASSWORD"),
        database=os.environ.get("DB_NAME"),
        port=int(os.environ.get("DB_PORT", 3306))
    )


"""" import pydoc 

def get_db_connection():
    try:
        connection = pyodbc.connect(
            "DRIVER={ODBC Driver 17 for SQL Server};"
            "SERVER=localhost;"          # or your server name
            "DATABASE=grocery_mg;"
            "Trusted_Connection=yes;"    # for Windows Authentication
        )
        return connection
    except Exception as e:
        print("Database connection failed:", e)
        return None
"""