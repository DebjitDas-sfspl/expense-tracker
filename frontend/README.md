# Moneta frontend

A plain HTML, CSS, and JavaScript frontend for the Expense Tracker FastAPI backend. Tailwind CSS is loaded from its CDN; the custom layout and responsive styles live in `styles.css`.

## Run it

1. Start the backend from the repository root: `uvicorn app.main:app --reload`.
2. In another terminal, run `python frontend/server.py`.
3. Open `http://127.0.0.1:5500` and register or sign in.

The included standard-library server serves the static files and proxies API calls to the backend. This keeps the frontend and API same-origin in the browser, so the backend does not need CORS changes. Change `API_ORIGIN` in `server.py` if your backend uses another address. Amounts are displayed in Indian rupees (INR). Category IDs are submitted to the API as entered; the backend currently does not expose a category list route, so use IDs that exist in your database. Category names shown in summaries come from backend responses.

The app uses the existing endpoints: `/api/auth/register`, `/api/auth/login`, `/api/auth/me`, `/expenses/`, `/expenses/summary/monthly`, and `/api/budgets/`. Login form data and bearer token handling follow the backend's OAuth2 password flow.
