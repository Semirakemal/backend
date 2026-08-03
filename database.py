import sqlite3

connection = sqlite3.connect("student.db")

cursor = connection.cursor()

cursor.execute(""" 
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age INTEGER NOT NULL,
    parent TEXT NOT NULL
    )
    """)

connection.commit()
connection.close()

print("database created successefully!")
