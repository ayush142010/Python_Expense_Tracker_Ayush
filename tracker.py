from expense import Expense
from storage import load_expenses, save_expenses, DEFAULT_DATA_FILE


class ExpenseTracker:
    def __init__(self, data_file=DEFAULT_DATA_FILE):
        self.data_file = data_file
        self.expenses, self.next_id = load_expenses(self.data_file)


    def save(self):
        save_expenses(self.expenses, self.next_id, self.data_file)


    def add_expense(self, date_str, category, description, amount):
        expense = Expense(self.next_id, date_str, category, description, amount)
        self.expenses.append(expense)
        self.next_id += 1
        self.save()
        return expense

    def total_spending(self):
        return round(sum(e.amount for e in self.expenses), 2)

    def category_wise_spending(self):
        totals = {}
        for e in self.expenses:
            totals[e.category] = totals.get(e.category, 0) + e.amount
        return {k: round(v, 2) for k, v in sorted(totals.items(), key=lambda x: -x[1])}

    def search_expenses(self, keyword=None, category=None, date=None):
        results = self.expenses
        if keyword:
            keyword = keyword.lower()
            results = [e for e in results if keyword in e.description.lower()]
        if category:
            category = category.strip().lower()
            results = [e for e in results if e.category.lower() == category]
        if date:
            results = [e for e in results if e.date == date]
        return results

    def delete_expense(self, expense_id):
        before = len(self.expenses)
        self.expenses = [e for e in self.expenses if e.id != expense_id]
        deleted = before != len(self.expenses)
        if deleted:
            self.save()
        return deleted

    def all_expenses_sorted(self):
        return sorted(self.expenses, key=lambda e: e.date)
