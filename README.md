# Expense Tracker

A simple command-line Expense Tracker built in Python. It lets you add
daily expenses, categorize them, view total and category-wise spending,
search past expenses, and automatically saves/loads everything to a
JSON file so your data persists between runs.

## Features

- Add expenses with date, category, description, and amount
- Automatic categorization (e.g. "food" and "Food" are treated the same)
- View total spending
- View category-wise spending breakdown
- Search expenses by keyword, category, or date
- Delete an expense by ID
- Data is saved to `expenses.json` automatically after every change
  and reloaded automatically on startup

## Project Structure

```
expense_tracker/
├── main.py         # Entry point - menu-driven CLI
├── tracker.py       # ExpenseTracker class - core business logic
├── expense.py        # Expense class - data model for a single expense
├── storage.py         # Handles reading/writing expenses.json
├── utils.py            # Input validation and display helper functions
├── expenses.json        # Auto-generated data file (created on first run)
├── requirements.txt
└── README.md
```

This project is split into modules so each file has a single, clear
responsibility:
- **expense.py** defines what an expense *is*
- **storage.py** handles reading/writing to disk
- **tracker.py** contains the logic for adding, searching, totaling
- **utils.py** contains reusable input/output helpers
- **main.py** ties it all together into a menu

## Requirements

- Python 3.7+
- No external libraries required (uses only the Python standard library)

## How to Run

```bash
python main.py
```

You'll see a menu like this:

```
========================================
           EXPENSE TRACKER
========================================
1. Add Expense
2. View All Expenses
3. View Total Spending
4. View Category-wise Spending
5. Search Expenses
6. Delete Expense
7. Exit
========================================
```

Just enter the number of the option you want and follow the prompts.

## Example

```
Choose an option (1-7): 1

--- Add Expense ---
Date (YYYY-MM-DD) [Enter for today]:
Category (e.g., Food, Travel, Rent): Food
Description: Lunch at cafe
Amount: 250
Added expense #1: Food - 250.00
```

## Data Storage

All expenses are stored in `expenses.json`, in this format:

```json
{
    "expenses": [
        {
            "id": 1,
            "date": "2026-08-09",
            "category": "Food",
            "description": "Lunch at cafe",
            "amount": 250.0
        }
    ],
    "next_id": 2
}
```

This file is created automatically the first time you add an expense,
so there's nothing to set up manually.

## Possible Future Improvements

- Export expenses to CSV/Excel
- Monthly spending reports and charts
- Budget limits with alerts
- A simple GUI (Tkinter) or web interface (Flask)
