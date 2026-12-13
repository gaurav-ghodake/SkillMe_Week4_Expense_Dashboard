
from flask import Flask, render_template, request, redirect, url_for, flash
import db

app = Flask(__name__)
app.secret_key = "week4_expense_dashboard"

DB_PATH = "expenses.db"

# Create database table
db.create_table(DB_PATH)


@app.route("/")
def dashboard():
    total = db.get_total_spent(DB_PATH)
    categories = db.get_category_totals(DB_PATH)

    return render_template(
        "index.html",
        total=total,
        categories=categories
    )


@app.route("/expenses", methods=["GET", "POST"])
def expenses():

    if request.method == "POST":
        date = request.form.get("date", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()
        amount = request.form.get("amount", "").strip()

        try:
            db.add_expense(
                date, category, description, amount, DB_PATH
            )
            flash("Expense added successfully!", "success")
            return redirect(url_for("expenses"))

        except (ValueError, TypeError):
            flash("Invalid expense details. Please check the amount, date and category.", "error")

    month = request.args.get("month", "").strip()

    if month:
        try:
            from datetime import datetime
            datetime.strptime(month, "%Y-%m")
        except ValueError:
            flash("Invalid month format. Use YYYY-MM.", "error")
            month = ""

    all_expenses = db.get_all_expenses(DB_PATH, month or None)

    return render_template(
        "expenses.html",
        expenses=all_expenses,
        month=month
    )


if __name__ == "__main__":
    app.run(debug=True)
