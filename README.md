# PyAnalytics - Expense Tracker Dashboard

## Project Overview

PyAnalytics is a Python-based expense tracking application developed as part of my SkillMe Remote Python Internship - Week 4.

The application provides a web dashboard to manage expenses, calculate total spending, view category-wise reports, filter expenses by month, and import expense records from CSV files.

## Features

- Flask-based web dashboard
- SQLite database integration
- Total expense calculation
- Category-wise expense reports
- Monthly expense filtering
- Add new expenses through an HTML form
- Invalid amount validation
- CSV expense importing through the command line
- Automated testing using pytest
- Data cleaning and validation

## Technologies Used

- Python
- Flask
- SQLite
- HTML
- CSS
- Jinja2
- Pytest
- CSV

## Project Structure

```text
SkillMe_Week4_Expense_Dashboard/
|
|-- app.py
|-- db.py
|-- import_csv.py
|-- test_app.py
|-- requirements.txt
|-- README.md
|-- expenses.db
|
|-- templates/
|   |-- index.html
|   |-- expenses.html
|
|-- data/
|   |-- expenses.csv
|
|-- dashboard.png
|-- expenses.png
|-- test_results.png
```

## Installation

1. Install Python on your computer.
2. Open Command Prompt inside the project folder.
3. Install the required libraries:

```bash
python -m pip install -r requirements.txt
```

## Import Expenses from CSV

Place your CSV file inside the data folder.

Run the following command:

```bash
python import_csv.py
```

The program validates and imports expense records into the SQLite database.

## Run the Application

Start the Flask web application:

```bash
python -m flask --app app run
```

Open your browser and visit:

http://127.0.0.1:5000

## Run Automated Tests

Execute the following command:

```bash
python -m pytest -v
```

The project includes four automated tests covering:

- Cleaning invalid expense records
- Category-wise expense totals
- Monthly expense filtering
- Adding expenses and validating amounts

## Screenshots

The project includes screenshots of:

- Expense Dashboard
- Expense Management Page
- Automated Test Results

## Project Outcome

Successfully developed a local expense tracking web application using Flask and SQLite.

The application supports CSV importing, expense management, monthly filtering, data validation, and automated testing.

## Internship Details

**Organization:** SkillMe

**Internship:** Remote Python Internship

**Week:** Week 4 - Web Dashboard, Tests and Demo

**Project:** PyAnalytics - Local Automation and Data Processing Hub
