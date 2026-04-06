import os
import pyodbc as odbc
from dotenv import load_dotenv

load_dotenv()

DRIVER_NAME = 'ODBC Driver 17 for SQL Server'
SERVER_NAME = os.getenv("DB_SERVER")
PORT= os.getenv("DB_PORT")
DATABASE_NAME = os.getenv("DB_DATABASE")
USERNAME = os.getenv("DB_USER")
PASSWORD = os.getenv("DB_PASSWORD")

connection_string = f"""
DRIVER={{{DRIVER_NAME}}};
SERVER={SERVER_NAME},{PORT};
DATABASE={DATABASE_NAME};
uid={USERNAME};
pwd={PASSWORD};
"""

def get_connection():
    return odbc.connect(connection_string)