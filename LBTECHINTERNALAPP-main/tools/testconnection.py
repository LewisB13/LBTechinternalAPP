import sqlite3
import os



try:
    connection = sqlite3.connect('../refurbishment.db')
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users")
    rows = cursor.fetchall()
    for row in rows:
        print(row)
    connection.close()
except sqlite3.Error as error:
    print("Error: ", error)
print("Current working directory:", os.getcwd())
