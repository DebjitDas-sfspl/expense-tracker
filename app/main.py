from fastapi import FastAPI
from app.api.expenses import router as expense_router

app = FastAPI(
    title="Expense Tracker API",
    description="Expense Tracker API using FastAPI and PostgreSQL",
    version="2.0.0"
)

app.include_router(expense_router)