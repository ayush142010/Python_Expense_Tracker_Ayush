import os

from tracker import ExpenseTracker
from utils import print_expenses, get_valid_date, get_valid_amount


def action_add(tracker):
    print("\n--- Add Expense ---")
    date_str = get_valid_date()
    category = input("Category (e.g., Food, Travel, Rent): ").strip() or "Uncategorized"
    description = input("Description: ").strip() or "-"
    amount = get_valid_amount()
    expense = tracker.add_expense(date_str, category, description, amount)
    print(f"Added expense #{expense.id}: {expense.category} - {expense.amount:.2f}\n")


def action_view_all(tracker):
    print("\n--- All Expenses ---")
    print_expenses(tracker.all_expenses_sorted())


def action_view_total(tracker):
    print("\n--- Total Spending ---")
    print(f"Total: {tracker.total_spending():.2f}\n")


def action_view_by_category(tracker):
    print("\n--- Category-wise Spending ---")
    totals = tracker.category_wise_spending()
    if not totals:
        print("No expenses recorded yet.\n")
        return
    for category, amount in totals.items():
        print(f"{category:<20}{amount:>10.2f}")
    print("-" * 30)
    print(f"{'Total':<20}{tracker.total_spending():>10.2f}\n")


def action_search(tracker):
    print("\n--- Search Expenses ---")
    print("Leave a field blank to skip it.")
    keyword = input("Keyword in description: ").strip() or None
    category = input("Category: ").strip() or None
    date_str = input("Date (YYYY-MM-DD): ").strip() or None
    results = tracker.search_expenses(keyword=keyword, category=category, date=date_str)
    print(f"\nFound {len(results)} matching expense(s):")
    print_expenses(results)


def action_delete(tracker):
    print("\n--- Delete Expense ---")
    action_view_all(tracker)
    if not tracker.expenses:
        return
    try:
        expense_id = int(input("Enter ID of expense to delete: ").strip())
    except ValueError:
        print("Invalid ID.\n")
        return
    if tracker.delete_expense(expense_id):
        print(f"Deleted expense #{expense_id}.\n")
    else:
        print(f"No expense found with ID {expense_id}.\n")


def print_menu():
    print("=" * 40)
    print("           EXPENSE TRACKER")
    print("=" * 40)
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. View Total Spending")
    print("4. View Category-wise Spending")
    print("5. Search Expenses")
    print("6. Delete Expense")
    print("7. Exit")
    print("=" * 40)


def main():
    tracker = ExpenseTracker()
    print(f"Loaded {len(tracker.expenses)} existing expense(s) from '{os.path.basename(tracker.data_file)}'.\n")

    actions = {
        "1": action_add,
        "2": action_view_all,
        "3": action_view_total,
        "4": action_view_by_category,
        "5": action_search,
        "6": action_delete,
    }

    while True:
        print_menu()
        choice = input("Choose an option (1-7): ").strip()
        if choice == "7":
            print("Data saved. Goodbye!")
            break
        action = actions.get(choice)
        if action:
            action(tracker)
        else:
            print("Invalid choice. Please select a number between 1 and 7.\n")


if __name__ == "__main__":
    main()
