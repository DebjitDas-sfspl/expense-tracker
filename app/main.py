
from fastapi import FastAPI

from app.api.expenses import router as expense_router


app = FastAPI(
    title="Expense Tracker API",
    description="A simple CRUD API using FastAPI and in-memory storage",
    version="1.0.0"
)


app.include_router(expense_router)
