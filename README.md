# Student CSV to SQLite

A Python script that reads student records from a CSV file (`students.csv`) and imports them into a local SQLite database (`students.db`).

## Project Structure

- **`students.csv`** — Sample CSV input containing student `name` and `email` columns.
- **`import_students.py`** — Creates the `students` table in `students.db`, inserts rows from `students.csv`, and prints saved records.

## How to Run

```bash
python import_students.py
```

Ensure `students.csv` is in the same directory before running the script.
