from models import Expense, ExpenseCreate
from typing import Optional
from collections import defaultdict


class ExpenseStore:
    def __init__(self):
        self._expenses: dict[int, Expense] = {}
        self._next_id: int = 1

    def add(self, data: ExpenseCreate) -> Expense:
        expense = Expense(id=self._next_id, **data.model_dump())
        self._expenses[self._next_id] = expense
        self._next_id += 1
        return expense

    def list_all(self, category: Optional[str] = None) -> list[Expense]:
        expenses = list(self._expenses.values())
        if category:
            expenses = [e for e in expenses if e.category.lower() == category.lower()]
        return expenses

    def delete(self, expense_id: int) -> bool:
        if expense_id not in self._expenses:
            return False
        del self._expenses[expense_id]
        return True

    def summary(self) -> dict:
        totals: dict[str, float] = defaultdict(float)
        for expense in self._expenses.values():
            totals[expense.category] += expense.amount
        return {
            "total_overall": round(sum(totals.values()), 2),
            "by_category": {k: round(v, 2) for k, v in sorted(totals.items())},
        }


# Singleton store shared across the app
expense_store = ExpenseStore()
