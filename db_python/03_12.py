import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="123456"
    )

    if connection.is_connected():
        print("MySQL Connected Successfully!")

        cursor = connection.cursor()

        cursor.execute("CREATE DATABASE IF NOT EXISTS CollegeDB")
        print("Database Created Successfully!")

        cursor.execute("USE CollegeDB")

        create_table_query = """
            CREATE TABLE IF NOT EXISTS users (
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) UNIQUE NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """

        cursor.execute(create_table_query)
        print("Table Created Successfully!")

except Error as e:
    print("Error occurred:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL Connection Closed!")