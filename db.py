
import sqlite3
from datetime import datetime


def connect_db(db_path="expenses.db"):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def create_table(db_path="expenses.db"):
    conn = connect_db(db_path)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date TEXT NOT NULL,
            category TEXT NOT NULL,
            description TEXT,
            amount REAL NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def add_expense(date, category, description, amount, db_path="expenses.db"):
    amount = float(amount)

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    datetime.strptime(date, "%Y-%m-%d")

    if not category.strip():
        raise ValueError("Category cannot be empty.")

    conn = connect_db(db_path)

    conn.execute(
        """INSERT INTO expenses
        (date, category, description, amount)
        VALUES (?, ?, ?, ?)""",
        (date, category, description, amount)
    )

    conn.commit()
    conn.close()


def get_all_expenses(db_path="expenses.db", month=None):
    conn = connect_db(db_path)

    if month:
        rows = conn.execute(
            """SELECT * FROM expenses
            WHERE strftime('%Y-%m', date) = ?
            ORDER BY date DESC""",
            (month,)
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM expenses ORDER BY date DESC"
        ).fetchall()

    conn.close()
    return rows


def get_category_totals(db_path="expenses.db"):
    conn = connect_db(db_path)

    rows = conn.execute("""
        SELECT category, SUM(amount) AS total
        FROM expenses
        GROUP BY category
        ORDER BY total DESC
    """).fetchall()

    conn.close()
    return rows


def get_total_spent(db_path="expenses.db"):
    conn = connect_db(db_path)

    result = conn.execute(
        "SELECT COALESCE(SUM(amount), 0) AS total FROM expenses"
    ).fetchone()

    conn.close()
    return result["total"]


def clean_expense_row(row):
    try:
        date = row["date"].strip()
        category = row["category"].strip()
        description = row.get("description", "").strip()
        amount = float(row["amount"])

        datetime.strptime(date, "%Y-%m-%d")

        if not category or amount <= 0:
            return None

        return {
            "date": date,
            "category": category,
            "description": description,
            "amount": amount
        }

    except (ValueError, TypeError, KeyError, AttributeError):
        return None
