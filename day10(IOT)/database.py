import mysql.connector

def get_connection():
    con = mysql.connector.connect(
        host="127.0.0.1",
        port="3307",
        user="root",
        password="8087247873",
        database="smart_agriculture"
    )
    return con
