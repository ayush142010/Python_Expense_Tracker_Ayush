import json
import os

from expense import Expense

DEFAULT_DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expenses.json")


def load_expenses(data_file=DEFAULT_DATA_FILE):
    if not os.path.exists(data_file):
        return [], 1

    try:
        with open(data_file, "r") as f:
            content = json.load(f)
    except (json.JSONDecodeError, IOError):
        print("Warning: could not read existing data file. Starting fresh.")
        return [], 1

    expenses = [Expense.from_dict(item) for item in content.get("expenses", [])]
    next_id = content.get("next_id", 1)
    return expenses, next_id


def save_expenses(expenses, next_id, data_file=DEFAULT_DATA_FILE):
    payload = {
        "expenses": [e.to_dict() for e in expenses],
        "next_id": next_id,
    }
    try:
        with open(data_file, "w") as f:
            json.dump(payload, f, indent=4)
        return True
    except IOError as e:
        print(f"Error saving data: {e}")
        return False
