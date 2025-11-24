"""Utility script to create the SQLite dataset for Task 7."""

from pathlib import Path
import sqlite3


DB_PATH = Path(__file__).with_name("sales_data.db")

# Example sales transactions: (product, quantity, price_per_unit)
SAMPLE_DATA = [
    ("Keyboard", 12, 49.99),
    ("Keyboard", 7, 52.50),
    ("Mouse", 25, 19.99),
    ("Mouse", 18, 21.50),
    ("Monitor", 9, 189.00),
    ("Monitor", 4, 210.75),
    ("USB-C Cable", 30, 12.99),
    ("USB-C Cable", 22, 11.49),
    ("Laptop Stand", 10, 38.00),
    ("Laptop Stand", 6, 40.50),
]


def build_database(db_path: Path = DB_PATH) -> None:
    """Create the sales_data.db file with a single sales table."""
    if db_path.exists():
        db_path.unlink()

    with sqlite3.connect(db_path) as conn:
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE sales (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL
            );
            """
        )
        cur.executemany(
            "INSERT INTO sales (product, quantity, price) VALUES (?, ?, ?);",
            SAMPLE_DATA,
        )
        conn.commit()


if __name__ == "__main__":
    build_database()
    print(f"Created SQLite database at {DB_PATH.resolve()}")

