
import csv
import db
from pathlib import Path

# Define file locations
BASE_DIR = Path(__file__).resolve().parent
CSV_FILE = BASE_DIR / "data" / "expenses.csv"
DATABASE = BASE_DIR / "expenses.db"


def import_expenses():
    db.create_table(str(DATABASE))

    imported = 0
    rejected = 0

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            cleaned = db.clean_expense_row(row)

            if cleaned is None:
                rejected += 1
                continue

            try:
                db.add_expense(
                    cleaned["date"],
                    cleaned["category"],
                    cleaned["description"],
                    cleaned["amount"],
                    str(DATABASE)
                )
                imported += 1

            except (ValueError, TypeError):
                rejected += 1

    print("CSV Import Completed!")
    print("Successfully imported:", imported)
    print("Rejected records:", rejected)


if __name__ == "__main__":
    import_expenses()
