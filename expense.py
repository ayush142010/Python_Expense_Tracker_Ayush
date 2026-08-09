class Expense:

    def __init__(self, expense_id, date, category, description, amount):
        self.id = expense_id
        self.date = date
        self.category = category.strip().title()
        self.description = description.strip()
        self.amount = round(float(amount), 2)

    def to_dict(self):
        return {
            "id": self.id,
            "date": self.date,
            "category": self.category,
            "description": self.description,
            "amount": self.amount,
        }

    @staticmethod
    def from_dict(data):
        """Create an Expense object from a dictionary (loaded from JSON)."""
        return Expense(
            expense_id=data["id"],
            date=data["date"],
            category=data["category"],
            description=data["description"],
            amount=data["amount"],
        )

    def __repr__(self):
        return f"Expense(id={self.id}, date={self.date}, category={self.category}, amount={self.amount})"
