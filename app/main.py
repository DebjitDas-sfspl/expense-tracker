from fastapi import FastAPI
from app.api.expenses import router as expense_router
from app.api.auth import router as auth_router
from app.api.budget import router as budget_router

app = FastAPI(
    title="Expense Tracker API",
    description="Expense Tracker API using FastAPI and PostgreSQL",
    version="2.0.0"
)

app.include_router(expense_router)
app.include_router(auth_router, prefix="/api")
app.include_router(budget_router,prefix="/api")