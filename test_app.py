
import db
import pytest


def test_clean_bad_row():
    bad_row = {
        "date": "invalid-date",
        "category": "Food",
        "description": "Lunch",
        "amount": "abc"
    }

    result = db.clean_expense_row(bad_row)

    assert result is None


def test_category_totals(tmp_path):
    database = str(tmp_path / "test.db")
    db.create_table(database)

    db.add_expense("2025-03-01", "Food", "Lunch", 100, database)
    db.add_expense("2025-03-02", "Food", "Dinner", 200, database)
    db.add_expense("2025-03-03", "Travel", "Bus", 50, database)

    totals = db.get_category_totals(database)

    result = {row["category"]: row["total"] for row in totals}

    assert result["Food"] == 300
    assert result["Travel"] == 50


def test_month_filter(tmp_path):
    database = str(tmp_path / "test.db")
    db.create_table(database)

    db.add_expense("2025-03-01", "Food", "Lunch", 100, database)
    db.add_expense("2025-04-01", "Travel", "Bus", 200, database)

    expenses = db.get_all_expenses(database, "2025-03")

    assert len(expenses) == 1
    assert expenses[0]["category"] == "Food"


def test_add_expense(tmp_path):
    database = str(tmp_path / "test.db")
    db.create_table(database)

    db.add_expense("2025-03-01", "Food", "Lunch", 150, database)

    expenses = db.get_all_expenses(database)

    assert len(expenses) == 1
    assert expenses[0]["amount"] == 150

    with pytest.raises(ValueError):
        db.add_expense("2025-03-02", "Food", "Dinner", -50, database)
