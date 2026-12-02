import csv
import sqlite3

connection = sqlite3.connect("students.db")
cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL
)
""")

with open("students.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        cursor.execute(
            "INSERT INTO students (name, email) VALUES (?, ?)",
            (row["name"], row["email"])
        )

connection.commit()

cursor.execute("SELECT name, email FROM students")

print("Students saved in SQLite:")
for row in cursor.fetchall():
    print(row)

connection.close()
