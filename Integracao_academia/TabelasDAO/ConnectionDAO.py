import mysql.connector
from mysql.connector import connect
from mysql.connector import Error
DB_CONFIG = {
        "host": "localhost",
        "user": "root",
        "password": "root",
        "database": "academia"
    }
def get_connection():
    try:
        connection = connect(**DB_CONFIG)
        if connection.is_connected():
            return connection
    except Error as e:
        print(f"Erro ao connectar ao MySQL: {e}")
    return None

def close_connection(connection,cursor=None):
    if cursor:
        cursor.close()
    if connection and connection.is_connected():
        connection.close()