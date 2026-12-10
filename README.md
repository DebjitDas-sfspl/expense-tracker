# Expense Tracker API

A backend Expense Tracker application built using **Python, FastAPI, SQLAlchemy 2.0, PostgreSQL, Alembic, and Docker**.

The project started with in-memory storage and was later upgraded to PostgreSQL for persistent data storage. It was subsequently refactored using **Clean Architecture principles**, Repository Pattern, and Dependency Injection to separate business logic from framework and database-specific code.

## 1. Project Overview

The Expense Tracker API allows users to manage their expenses through RESTful API endpoints.

The application supports CRUD operations:

- Create a new expense.
- Retrieve all expenses.
- Retrieve an expense by ID.
- Update an existing expense.
- Delete an expense.

The project demonstrates backend development concepts, including REST API development, database integration, ORM, database migrations, Docker, and layered application architecture.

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
| Git & GitHub | Version control |

## 3. Project Structure

The project follows a layered structure inspired by **Clean Architecture**.

```text
expense-tracker/
│
├── app/
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── expenses.py
│   │   └── dependencies.py
│   │
│   ├── domain/
│   │   └── entities/
│   │       └── expense.py
│   │
│   ├── application/
│   │   ├── ports/
│   │   │   └── expense_repository.py
│   │   │
│   │   └── use_cases/
│   │       ├── create_expense.py
│   │       ├── get_expense.py
│   │       ├── get_all_expenses.py
│   │       ├── update_expense.py
│   │       └── delete_expense.py
│   │
│   ├── adapters/
│   │   └── persistence/
│   │       └── sqlalchemy_expense_repository.py
│   │
│   ├── db/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   └── database.py
│   │
│   ├── models/
│   │   └── expense.py
│   │
│   ├── schemas/
│   │   └── expense.py
│   │
│   └── main.py
│
├── alembic/
│   ├── versions/
│   │   └── create_expenses_table.py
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

**Purpose:** Handles incoming HTTP requests and sends responses to clients.

Files:

- `expenses.py`: Defines the expense CRUD endpoints using FastAPI.
- `dependencies.py`: Creates and provides application use cases through FastAPI dependency injection.

This layer communicates with the Application Layer. It handles HTTP-specific responsibilities, such as request parameters and HTTP status codes.

#### 2. `domain/` – Domain Layer

**Purpose:** Contains the core business entities of the application.

File:

- `entities/expense.py`: Defines the pure Python Expense entity.

The Domain Entity represents an expense independently of the database or web framework.

It does not depend on FastAPI, SQLAlchemy, or Pydantic.

#### 3. `application/` – Application Layer

**Purpose:** Contains the application's business operations and defines what the application needs from external systems.

It has two main folders:

**`ports/`**

- `expense_repository.py`: Defines the repository interface using an abstract base class.

It specifies the database operations required by the application, such as `create()`, `get_by_id()`, `get_all()`, `update()`, and `delete()`.

It defines *what operations are required*, not how they are implemented.

**`use_cases/`**

Contains individual classes responsible for specific application operations:

| File | Responsibility |
|---|---|
| `create_expense.py` | Creates a new expense |
| `get_expense.py` | Retrieves an expense by ID |
| `get_all_expenses.py` | Retrieves all expenses |
| `update_expense.py` | Updates an existing expense |
| `delete_expense.py` | Deletes an expense |

Each use case depends on the repository interface rather than directly accessing PostgreSQL or SQLAlchemy.

#### 4. `adapters/` – Adapter Layer

**Purpose:** Implements the interfaces defined by the Application Layer and connects the application to external technologies.

File:

- `persistence/sqlalchemy_expense_repository.py`

This file implements the `ExpenseRepository` interface using SQLAlchemy.

Its responsibilities include:

- Performing database CRUD operations.
- Converting Domain Entities into SQLAlchemy ORM objects.
- Converting SQLAlchemy ORM objects back into Domain Entities.
- Managing database persistence through SQLAlchemy sessions.

This allows the application to use PostgreSQL without making the business logic directly dependent on SQLAlchemy.

#### 5. `db/` – Database Configuration

**Purpose:** Manages database connection and SQLAlchemy configuration.

Files:

- `base.py`: Provides the SQLAlchemy declarative base and model metadata.
- `database.py`: Configures the database engine, session factory, and `get_db()` dependency.

#### 6. `models/` – Database Models

**Purpose:** Defines SQLAlchemy ORM models representing database tables.

File:

- `expense.py`: Defines the SQLAlchemy Expense model and its database columns.

**Important distinction:**

| File | Purpose |
|---|---|
| `domain/entities/expense.py` | Pure Python business entity |
| `models/expense.py` | SQLAlchemy ORM model representing the database table |
| `schemas/expense.py` | Pydantic models for API request and response validation |

These three files represent different responsibilities and should not be treated as interchangeable.

#### 7. `schemas/` – Pydantic Schemas

**Purpose:** Defines the structure and validation rules for API data.

File:

- `expense.py`: Contains schemas such as `ExpenseCreate`, `ExpenseUpdate`, and `ExpenseResponse`.

These schemas validate incoming request data and define the response structure returned by the API.

#### 8. `alembic/` – Database Migrations

**Purpose:** Manages database schema changes over time.

- `versions/`: Stores migration scripts.
- `env.py`: Configures Alembic to use the application's SQLAlchemy metadata.

#### 9. Root Configuration Files

| File | Purpose |
|---|---|
| `main.py` | Creates the FastAPI application and registers routers |
| `alembic.ini` | Alembic configuration |
| `compose.yaml` | Defines the PostgreSQL Docker service |
| `requirements.txt` | Lists Python dependencies |
| `.env` | Stores local environment variables |
| `.env.example` | Provides an environment configuration template |
| `.gitignore` | Excludes files such as `.env` and virtual environments from Git |

**Architecture note:** The Domain and Application Layers should not directly import FastAPI or SQLAlchemy. Framework-specific and database-specific implementations belong in the outer layers.

## 4. Development Journey

### Phase 1: Initial CRUD API

Started by creating a basic Expense Tracker API using FastAPI.

Implemented:

- FastAPI application setup.
- Expense data model using Pydantic.
- API routing using APIRouter.
- Service layer for business logic.
- In-memory storage using a Python dictionary.
- Create, Read, Update, and Delete operations.
- API testing through Swagger UI.

**Limitation:** Data stored in a Python dictionary was temporary and disappeared when the application restarted.

### Phase 2: PostgreSQL Integration

Moved the application from in-memory storage to PostgreSQL.

Implemented:

- PostgreSQL database setup using Docker.
- Docker Compose configuration.
- Environment variable configuration using `.env`.
- Database connection using SQLAlchemy.
- SQLAlchemy engine and session management.
- Database dependency using `get_db()`.
- SQLAlchemy ORM model for the Expense entity.

The FastAPI application runs locally, while PostgreSQL runs inside Docker.

### Phase 3: Database Migrations with Alembic

Integrated Alembic to manage database schema changes.

Implemented:

- Initialized Alembic.
- Configured `alembic/env.py`.
- Connected Alembic with SQLAlchemy metadata.
- Created the initial migration for the `expenses` table.
- Applied the migration using `alembic upgrade head`.
- Verified the database tables and migration version.

**Create migration:**

```bash
alembic revision --autogenerate -m "create expenses table"
```

**Apply migration:**

```bash
alembic upgrade head
```

**Check current migration:**

```bash
alembic current
```

Alembic manages database structure changes, such as creating tables and modifying columns.

### Phase 4: Clean Architecture Refactoring

Refactored the application to separate business logic from FastAPI and SQLAlchemy.

Implemented:

- Created a pure Python Domain Entity.
- Created the Expense Repository interface (Port).
- Implemented the SQLAlchemy Expense Repository (Adapter).
- Created separate application use cases for CRUD operations.
- Introduced Dependency Injection for providing use cases.
- Refactored API endpoints to communicate with use cases.
- Separated Domain Entities, ORM Models, and Pydantic Schemas.
- Applied the Repository Pattern.

**Main objective:** Business logic should not directly depend on FastAPI or SQLAlchemy.

### Phase 5: API and Database Verification

Tested the API through Swagger UI and verified database records through pgAdmin 4.

The CRUD endpoints are designed to support:

- Expense creation.
- Retrieving all expenses.
- Retrieving individual expenses.
- Updating expenses.
- Deleting expenses.

## 5. Expense Data Model

The Expense entity contains the following fields:

| Field | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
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

## 6. API Endpoints

Base URL:

```text
http://127.0.0.1:8000
```

| Method | Endpoint | Description |
|---|---|---|
| POST | `/expenses/` | Create an expense |
| GET | `/expenses/` | Retrieve all expenses |
| GET | `/expenses/{expense_id}` | Retrieve expense by ID |
| PUT | `/expenses/{expense_id}` | Update an expense |
| DELETE | `/expenses/{expense_id}` | Delete an expense |

### Swagger Documentation

After starting the application, open:

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to explore and test the API endpoints.

## 7. Database Configuration

PostgreSQL runs inside a Docker container.

The application connects to the database through environment variables.

Example `.env` configuration:

```env
POSTGRES_DB=expense_tracker
POSTGRES_USER=expense_user
POSTGRES_PASSWORD=your_password
POSTGRES_PORT=5434
POSTGRES_HOST=localhost
```

The actual `.env` file is excluded from Git using `.gitignore`.

A `.env.example` file is provided as a configuration template.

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

The database uses a Docker named volume to retain its data across container restarts.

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

Update the database credentials as required.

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

## 9. Important Concepts Practiced

- REST API architecture.
- FastAPI routers and dependency injection.
- Pydantic validation.
- Separation of API, Domain, Application, and Adapter layers.
- Clean Architecture principles.
- Repository Pattern.
- Ports and Adapters.
- SQLAlchemy ORM.
- Database connections and sessions.
- PostgreSQL database management.
- Alembic migrations and schema versioning.
- Docker images and containers.
- Docker Compose configuration.
- Environment variables and `.env` management.
- Git branches, commits, and remote repositories.
- API testing using Swagger UI.
- Database verification using pgAdmin.

## 10. Current Project Status

**Implemented:**

- Initial FastAPI CRUD implementation.
- PostgreSQL integration.
- SQLAlchemy ORM model.
- Database connection and session management.
- Alembic initialization and initial migration.
- Database-backed CRUD repository.
- Domain Entity and Repository interface.
- Separate application use cases for CRUD operations.
- SQLAlchemy repository adapter.
- FastAPI dependency injection for use cases.
- Refactored API routes.
- Docker Compose configuration for PostgreSQL.

**Potential future improvements:**

- Add automated tests using Pytest.
- Implement user authentication and authorization.
- Add user-wise expense management.
- Implement filtering, sorting, and pagination.
- Add expense summaries and monthly reports.
- Implement database relationships and foreign keys.
- Containerize the FastAPI application.
- Add CI/CD automation.

## 11. Repository

GitHub: https://github.com/Debjit9734/Expense-Tracker

---

**Project:** Expense Tracker API  
**Purpose:** Hands-on Backend Development Practice  
**Current Architecture:** Clean Architecture (FastAPI + SQLAlchemy + PostgreSQL)  
**Database:** PostgreSQL (Docker)  
**Database Migration Tool:** Alembic  
**Design Patterns:** Repository Pattern and Dependency Injection