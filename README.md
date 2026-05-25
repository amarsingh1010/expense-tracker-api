# Expense Tracker API

A lightweight FastAPI expense tracker using in-memory storage.

## Setup

```bash
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

API is available at `http://localhost:8000`  
Interactive docs at `http://localhost:8000/docs`

---

## Endpoints

### ➕ Add an expense
```
POST /expenses
```
```json
{
  "amount": 49.99,
  "category": "Food",
  "description": "Dinner at restaurant",
  "date": "2026-05-25"
}
```

### 📋 List all expenses
```
GET /expenses
GET /expenses?category=Food
```

### ❌ Delete an expense
```
DELETE /expenses/{id}
```

### 📊 Summary by category
```
GET /expenses/summary
```

**Example response:**
```json
{
  "total_overall": 149.97,
  "by_category": {
    "Food": 99.98,
    "Travel": 49.99
  }
}
```

---

> **Note:** Data is in-memory only — it resets when the server restarts.
