from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import JSONResponse
from models import Expense, ExpenseCreate
from storage import expense_store
from typing import Optional
from datetime import date

app = FastAPI(
    title="Expense Tracker API",
    description="A simple in-memory expense tracker",
    version="1.0.0",
)


@app.post("/expenses", response_model=Expense, status_code=201)
def add_expense(expense: ExpenseCreate):
    """Add a new expense."""
    return expense_store.add(expense)


@app.get("/expenses", response_model=list[Expense])
def list_expenses(category: Optional[str] = Query(default=None, description="Filter by category")):
    """List all expenses, optionally filtered by category."""
    return expense_store.list_all(category=category)


@app.delete("/expenses/{expense_id}", status_code=204)
def delete_expense(expense_id: int):
    """Delete an expense by ID."""
    deleted = expense_store.delete(expense_id)
    if not deleted:
        raise HTTPException(status_code=404, detail=f"Expense with id {expense_id} not found")
    return JSONResponse(status_code=204, content=None)


@app.get("/expenses/summary")
def get_summary():
    """Get total spending grouped by category."""
    return expense_store.summary()
