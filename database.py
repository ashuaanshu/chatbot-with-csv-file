import mysql.connector
from mysql.connector import Error

db_config ={
    "host": "localhost",
    "user": "root",
    "password": "ashu",
    "database": "dataset"
}

def db_conn():
    try:
        connection = mysql.connector.connect(**db_config)
        if connection.is_connected():
            print("Successfully connected to the database")
            return connection
    except Error as e:
        print(f"Error: {e}")
        return None


db_conn()
