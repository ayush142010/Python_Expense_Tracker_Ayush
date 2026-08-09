from datetime import datetime


def print_expenses(expenses):
    if not expenses:
        print("No expenses found.\n")
        return
    print(f"{'ID':<5}{'Date':<12}{'Category':<15}{'Description':<25}{'Amount':>10}")
    print("-" * 67)
    for e in expenses:
        print(f"{e.id:<5}{e.date:<12}{e.category:<15}{e.description[:24]:<25}{e.amount:>10.2f}")
    print()


def get_valid_date():
    while True:
        date_str = input("Date (YYYY-MM-DD) [Enter for today]: ").strip()
        if not date_str:
            return datetime.now().strftime("%Y-%m-%d")
        try:
            datetime.strptime(date_str, "%Y-%m-%d")
            return date_str
        except ValueError:
            print("Invalid date format. Please use YYYY-MM-DD.")


def get_valid_amount():
    while True:
        amount_str = input("Amount: ").strip()
        try:
            amount = float(amount_str)
            if amount <= 0:
                print("Amount must be greater than 0.")
                continue
            return amount
        except ValueError:
            print("Invalid amount. Please enter a number.")
