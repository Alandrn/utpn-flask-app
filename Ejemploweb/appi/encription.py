from dotenv import load_dotenv
import os
import mysql.connector
from mysql.connector import Error

load_dotenv(dotenv_path=os.path.join(os.path.dirname(__file__), '.env'))

def conectar_bd():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            database=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASS"),
            use_pure=True
        )
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"❌ Error al conectar: {e}")
        return None