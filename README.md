# Expense Tracker API

A backend Expense Tracker application built using **Python, FastAPI, SQLAlchemy 2.0, PostgreSQL, Alembic, and Docker**.

The project started with in-memory storage and was later upgraded to PostgreSQL for persistent data storage. It was subsequently refactored using **Clean Architecture principles**, Repository Pattern, and Dependency Injection.

The application now also includes **JWT-based authentication, password hashing, and user-specific expense access**.

## 1. Project Overview

The Expense Tracker API allows registered users to manage their personal expenses through RESTful API endpoints.

The application supports:

- User registration and login.
- Password hashing using Argon2.
- JWT-based authentication.
- Protected API endpoints.
- User-specific expense management.
- Create, retrieve, update, and delete expenses.
- PostgreSQL database integration.

The project demonstrates backend development concepts, including REST API development, database integration, ORM, database migrations, authentication, authorization, Docker, and layered application architecture.

## 2. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API development |
| Pydantic | Request validation and response schemas |
| SQLAlchemy 2.0 | ORM and database operations |
| PostgreSQL | Relational database |
| Alembic | Database schema migrations |
| Docker | Running PostgreSQL in a container |
| Docker Compose | Managing database configuration |
| pgAdmin 4 | Database management and visualization |
| PyJWT | JWT token generation and verification |
| pwdlib + Argon2 | Secure password hashing |
| python-dotenv | Environment variable management |
| Git & GitHub | Version control |

## 3. Project Structure

The project follows a layered structure inspired by **Clean Architecture**.

```text
expense-tracker/
│
├── app/
│   ├── api/
│   │   ├── expenses.py
│   │   ├── auth.py
│   │   └── dependencies.py
│   │
│   ├── core/
│   │   └── security.py
│   │
│   ├── domain/
│   │   └── entities/
│   │       ├── expense.py
│   │       └── user.py
│   │
│   ├── application/
│   │   ├── ports/
│   │   │   ├── expense_repository.py
│   │   │   └── user_repository.py
│   │   │
│   │   └── use_cases/
│   │       ├── create_expense.py
│   │       ├── get_expense.py
│   │       ├── get_all_expenses.py
│   │       ├── update_expense.py
│   │       ├── delete_expense.py
│   │       ├── register_user.py
│   │       └── login_user.py
│   │
│   ├── adapters/
│   │   └── persistence/
│   │       ├── sqlalchemy_expense_repository.py
│   │       └── sqlalchemy_user_repository.py
│   │
│   ├── db/
│   │   ├── base.py
│   │   └── database.py
│   │
│   ├── models/
│   │   ├── expense.py
│   │   └── user.py
│   │
│   ├── schemas/
│   │   ├── expense.py
│   │   └── user.py
│   │
│   └── main.py
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── alembic.ini
├── compose.yaml
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
└── README.md
```

### Folder and File Responsibilities

#### 1. `api/` – API Layer

Handles incoming HTTP requests and sends responses to clients.

- `expenses.py`: Defines expense CRUD endpoints.
- `auth.py`: Defines registration, login, and authenticated profile endpoints.
- `dependencies.py`: Provides application use cases, database dependencies, and current-user authentication.

#### 2. `core/` – Security

- `security.py`: Contains password hashing, password verification, JWT generation, and JWT decoding functionality.

#### 3. `domain/` – Domain Layer

Contains pure Python business entities.

- `expense.py`: Defines the Expense entity.
- `user.py`: Defines the User entity.

These entities are independent of FastAPI, SQLAlchemy, and Pydantic.

#### 4. `application/` – Application Layer

Contains business operations and repository interfaces.

**Ports:**

- `expense_repository.py`: Defines the Expense Repository interface.
- `user_repository.py`: Defines the User Repository interface.

**Use Cases:**

| File | Responsibility |
|---|---|
| `create_expense.py` | Creates an expense |
| `get_expense.py` | Retrieves an expense by ID |
| `get_all_expenses.py` | Retrieves a user's expenses |
| `update_expense.py` | Updates an expense |
| `delete_expense.py` | Deletes an expense |
| `register_user.py` | Registers a new user |
| `login_user.py` | Authenticates a user and generates an access token |

#### 5. `adapters/` – Adapter Layer

Implements repository interfaces using SQLAlchemy.

- `sqlalchemy_expense_repository.py`: Handles expense database operations.
- `sqlalchemy_user_repository.py`: Handles user database operations.

#### 6. `models/` – Database Models

Contains SQLAlchemy ORM models.

- `expense.py`: Represents the expenses table.
- `user.py`: Represents the users table.

#### 7. `schemas/` – Pydantic Schemas

Defines API request and response structures.

- `expense.py`: ExpenseCreate, ExpenseUpdate, and ExpenseResponse.
- `user.py`: UserCreate and UserResponse.

#### 8. `db/` – Database Configuration

- `base.py`: Provides SQLAlchemy declarative base and model metadata.
- `database.py`: Configures the database engine, session factory, and `get_db()` dependency.

#### 9. `alembic/` – Database Migrations

Manages database schema changes over time.

- `versions/`: Stores migration scripts.
- `env.py`: Configures Alembic to use SQLAlchemy metadata.

## 4. Development Journey

### Phase 1: Initial CRUD API

Started with a basic FastAPI application.

Implemented:

- FastAPI application setup.
- Expense data model using Pydantic.
- API routing using APIRouter.
- Service layer for business logic.
- In-memory storage using a Python dictionary.
- Create, Read, Update, and Delete operations.
- API testing through Swagger UI.

**Limitation:** Data stored in a Python dictionary disappeared when the application restarted.

### Phase 2: PostgreSQL Integration

Moved from in-memory storage to PostgreSQL.

Implemented:

- PostgreSQL setup using Docker.
- Docker Compose configuration.
- Environment variables using `.env`.
- SQLAlchemy database connection.
- SQLAlchemy engine and session management.
- Database dependency using `get_db()`.
- SQLAlchemy ORM model for expenses.

The FastAPI application runs locally, while PostgreSQL runs inside Docker.

### Phase 3: Database Migrations with Alembic

Implemented:

- Initialized Alembic.
- Configured `alembic/env.py`.
- Connected Alembic with SQLAlchemy metadata.
- Created migration for the expenses table.
- Applied migrations using `alembic upgrade head`.
- Verified database tables and migration version.

### Phase 4: Clean Architecture Refactoring

Implemented:

- Pure Python Domain Entity.
- Expense Repository interface (Port).
- SQLAlchemy Expense Repository (Adapter).
- Separate application use cases for CRUD operations.
- Dependency Injection.
- Refactored API endpoints.
- Separation of Domain Entities, ORM Models, and Pydantic Schemas.
- Repository Pattern.

**Main objective:** Business logic should not directly depend on FastAPI or SQLAlchemy.

### Phase 5: JWT Authentication and User Access

Introduced user authentication and authorization to support multiple users.

#### 5.1 User Database Model

Created a User SQLAlchemy model with:

| Field | Description |
|---|---|
| id | Primary key |
| email | Unique user email |
| hashed_password | Securely hashed password |
| is_active | User account status |

Added a `user_id` foreign key to the Expense model to associate expenses with their owners.

Relationship:

- One user can have multiple expenses.
- Each expense belongs to a user.

#### 5.2 Password Hashing

Implemented password hashing using `pwdlib` with Argon2.

The application does not store plain-text passwords.

Implemented functions:

- `hash_password()`
- `verify_password()`

Password verification compares the submitted password with the stored hash.

#### 5.3 User Registration

Implemented the registration endpoint.

Features:

- Accepts email and password.
- Validates input using Pydantic.
- Checks whether the email is already registered.
- Hashes the password before saving.
- Stores the new user in PostgreSQL.

#### 5.4 JWT Authentication

Implemented JWT-based authentication using PyJWT.

Configuration is stored in environment variables:

```env
SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

Implemented:

- `create_access_token()`
- `decode_access_token()`

After successful login, the application generates an access token containing the user's identity in the `sub` claim.

The token has an expiration time.

#### 5.5 Login

Implemented the login endpoint using FastAPI's `OAuth2PasswordRequestForm`.

Login process:

1. User submits email and password.
2. Backend retrieves the user using the email.
3. Backend verifies the password against the stored hash.
4. Backend checks whether the account is active.
5. Backend generates a JWT access token.
6. Token is returned to the client.

Example login response:

```json
{
    "access_token": "your_jwt_access_token",
    "token_type": "bearer"
}
```

#### 5.6 Current User Authentication

Implemented `get_current_user()` as a FastAPI dependency.

Its responsibilities:

- Extracts the Bearer token from the Authorization header.
- Decodes and validates the JWT.
- Extracts the user ID from the token.
- Retrieves the corresponding user from PostgreSQL.
- Checks whether the user account is active.
- Returns the authenticated user.

Invalid or expired tokens are rejected with HTTP `401 Unauthorized`.

#### 5.7 Current User Profile

Implemented:

`GET /api/auth/me`

This protected endpoint returns information about the currently authenticated user.

Example response:

```json
{
    "id": 1,
    "email": "user@example.com",
    "is_active": true
}
```

#### 5.8 Per-User Expense Access

Updated the Expense Domain Entity, Repository interface, SQLAlchemy repository, use cases, and API endpoints to support user-specific expense access.

The authenticated user's ID is obtained from the JWT rather than accepting `user_id` from the client.

Implemented ownership-based operations:

- Create: Associates a new expense with the authenticated user.
- Read all: Retrieves only expenses belonging to the authenticated user.
- Read one: Retrieves an expense only if it belongs to the authenticated user.
- Update: Updates only the authenticated user's expense.
- Delete: Deletes only the authenticated user's expense.

Repository queries filter by both expense ID and user ID where applicable.

If a user tries to access another user's expense, the API returns `404 Not Found`.

This prevents users from accessing or modifying each other's expense records through the API.

**Authentication and authorization flow:**

```text
User
 |
 | Register / Login
 v
FastAPI Auth API
 |
 v
Password Verification
 |
 v
JWT Access Token
 |
 v
Client Stores Token
 |
 | Authorization: Bearer <token>
 v
Protected Expense API
 |
 v
get_current_user()
 |
 | Validate JWT and identify user
 v
Expense Use Case
 |
 | Pass authenticated user_id
 v
Expense Repository
 |
 | Filter records by user_id
 v
PostgreSQL
```

**Important security principle:** The backend determines ownership using the authenticated user's identity. The client cannot choose another user's ID to access their expenses.

## 5. Expense Data Model

| Field | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| user_id | Integer | Foreign key referencing users |
| title | String | Expense title |
| amount | Decimal / Numeric(12,2) | Expense amount |
| category | String | Expense category |
| description | String | Optional description |
| is_paid | Boolean | Payment status |

Example expense:

```json
{
    "title": "Electricity Bill",
    "amount": 1500.00,
    "category": "Utilities",
    "description": "Monthly electricity bill",
    "is_paid": false
}
```

The `user_id` is assigned by the backend from the authenticated user. It is not required in the expense request body.

## 6. API Endpoints

Base URL:

```text
http://127.0.0.1:8000
```

### Authentication Endpoints

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | `/api/auth/register` | Register a new user | No |
| POST | `/api/auth/login` | Login and receive JWT | No |
| GET | `/api/auth/me` | Retrieve current user profile | Yes |

### Expense Endpoints

| Method | Endpoint | Description | Authentication |
|---|---|---|---|
| POST | `/api/expenses/` | Create an expense | Yes |
| GET | `/api/expenses/` | Retrieve own expenses | Yes |
| GET | `/api/expenses/{expense_id}` | Retrieve own expense by ID | Yes |
| PUT | `/api/expenses/{expense_id}` | Update own expense | Yes |
| DELETE | `/api/expenses/{expense_id}` | Delete own expense | Yes |

### Authentication in Swagger UI

Open:

```text
http://127.0.0.1:8000/docs
```

Use the Authorize button to authenticate through the configured OAuth2 password flow.

Enter:

- Username: Registered email address.
- Password: Registered password.

Swagger obtains the JWT from the login endpoint and automatically attaches it to protected API requests.

The application uses the Bearer token scheme:

```http
Authorization: Bearer <access_token>
```

## 7. Database Configuration

PostgreSQL runs inside a Docker container.

Example `.env` configuration:

```env
POSTGRES_DB=expense_tracker
POSTGRES_USER=expense_user
POSTGRES_PASSWORD=your_password
POSTGRES_PORT=5434
POSTGRES_HOST=localhost

SECRET_KEY=your_secret_key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

The actual `.env` file is excluded from Git using `.gitignore`.

A `.env.example` file provides a configuration template without exposing real credentials.

### Docker Compose

Start PostgreSQL:

```bash
docker compose up -d db
```

Check running containers:

```bash
docker ps
```

Check PostgreSQL connection:

```bash
pg_isready -h localhost -p 5434
```

## 8. Running the Project Locally

### Step 1: Clone the repository

```bash
git clone https://github.com/Debjit9734/Expense-Tracker.git
```

### Step 2: Enter the project directory

```bash
cd Expense-Tracker
```

### Step 3: Create a virtual environment

```bash
python3 -m venv venv
```

Activate it:

```bash
source venv/bin/activate
```

### Step 4: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 5: Configure environment variables

Create a `.env` file using `.env.example` as a reference.

Configure database credentials and JWT settings.

Generate a secure JWT secret key, for example:

```bash
openssl rand -hex 32
```

### Step 6: Start PostgreSQL

```bash
docker compose up -d db
```

### Step 7: Apply database migrations

```bash
alembic upgrade head
```

### Step 8: Start FastAPI

```bash
uvicorn app.main:app --reload
```

### Step 9: Open Swagger

```text
http://127.0.0.1:8000/docs
```

Register an account, log in, authorize Swagger, and use the protected expense endpoints.

## 9. Important Concepts Practiced

- REST API architecture.
- FastAPI routers and dependency injection.
- Pydantic validation.
- Clean Architecture principles.
- Repository Pattern.
- Ports and Adapters.
- Domain Entities and Use Cases.
- SQLAlchemy ORM.
- PostgreSQL database management.
- Alembic migrations and schema versioning.
- Docker and Docker Compose.
- Environment variables and `.env` management.
- Password hashing using Argon2.
- JWT authentication.
- OAuth2 password flow.
- Bearer token authentication.
- FastAPI dependency-based authentication.
- User-specific data access and ownership checks.
- HTTP status codes and API error handling.
- Git branches, commits, and remote repositories.
- API testing using Swagger UI.
- Database verification using pgAdmin.

## 10. Current Project Status

**Implemented:**

- Initial FastAPI CRUD implementation.
- PostgreSQL integration.
- SQLAlchemy ORM models.
- Database connection and session management.
- Alembic initialization and migrations.
- Clean Architecture refactoring.
- Domain Entities and Repository interfaces.
- Separate application use cases.
- SQLAlchemy repository adapters.
- FastAPI dependency injection.
- User database model.
- Password hashing using Argon2.
- User registration.
- JWT token generation and verification.
- User login.
- Current-user authentication dependency.
- Protected current-user profile endpoint.
- User ownership integration across expense entities, repositories, use cases, and API endpoints.

**Remaining verification:**

- Complete two-user isolation tests for all expense endpoints.
- Verify that users cannot read, update, or delete another user's expenses.
- Handle existing expenses with a NULL `user_id` before enforcing non-null ownership at the database level.
- Add automated tests using Pytest.

**Potential future improvements:**

- Filtering, sorting, and pagination.
- Expense summaries and monthly reports.
- Automated testing and test coverage.
- Containerize the FastAPI application.
- CI/CD automation.
- Additional account-management functionality.

## 11. Repository

GitHub: https://github.com/Debjit9734/Expense-Tracker

---

**Project:** Expense Tracker API  
**Purpose:** Hands-on Backend Development Practice  
**Architecture:** Clean Architecture  
**Backend:** Python + FastAPI  
**ORM:** SQLAlchemy 2.0  
**Database:** PostgreSQL (Docker)  
**Migrations:** Alembic  
**Authentication:** JWT + OAuth2 Password Flow  
**Password Hashing:** Argon2  
**Design Patterns:** Repository Pattern and Dependency Injection

## 12. Recent Updates — December 14, 2026

This section records the latest project additions. Earlier README content is retained.

### Redis caching

- Added a Redis cache adapter behind the `CacheRepository` port.
- Monthly expense summaries are cached per user, year, month, and optional category for five minutes.
- Creating, updating, or deleting an expense clears that user's cached monthly summaries so later requests can reload current data.
- Redis runs through the existing Docker Compose configuration. Start it with `docker compose up -d redis`.
- The connection URL can be configured with `REDIS_URL`; it defaults to `redis://localhost:6379/0`.

### Frontend

- Added a separate `frontend/` folder with a responsive HTML, CSS, and JavaScript application styled with Tailwind CSS from its CDN.
- The interface supports account registration and login, a monthly spending dashboard, transaction creation/editing/deletion, and monthly budget management.
- Amounts are formatted as Indian rupees (INR).
- The frontend includes a small Python static server and same-origin API proxy, so the backend does not need CORS changes. The proxy forwards requests to `http://127.0.0.1:8000` by default; edit `API_ORIGIN` in `frontend/server.py` to use another backend address.
- The backend requires category IDs for expenses and budgets but does not provide a category-list endpoint. Enter IDs that exist in the database; category names in summaries come from backend responses.

To run the frontend, start the API as described above and run this from the repository root in another terminal:

```bash
python frontend/server.py
```

Then open `http://127.0.0.1:5500` in a browser. More frontend notes are in [frontend/README.md](frontend/README.md).

### Database schema reference

See [`schema.sql`](schema.sql) for the current PostgreSQL tables, columns, keys, relationships, indexes, and constraints. It is a readable schema reference; use Alembic migrations to apply schema changes to an application database.
