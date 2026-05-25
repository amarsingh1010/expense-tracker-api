from pydantic import BaseModel, Field
from datetime import date
from typing import Optional


class ExpenseCreate(BaseModel):
    amount: float = Field(..., gt=0, description="Expense amount (must be positive)")
    category: str = Field(..., min_length=1, description="Category (e.g. Food, Travel)")
    description: str = Field(..., min_length=1, description="Short description of the expense")
    date: date = Field(default_factory=date.today, description="Date of the expense")

    model_config = {
        "json_schema_extra": {
            "example": {
                "amount": 49.99,
                "category": "Food",
                "description": "Dinner at restaurant",
                "date": "2026-05-25",
            }
        }
    }


class Expense(ExpenseCreate):
    id: int = Field(..., description="Unique expense ID")
