# Customer Order & Billing System (PostgreSQL)

A beginner-friendly **Python CLI application** for managing customers, products, and billing orders with persistent **PostgreSQL** storage, built using clean OOP architecture (classes, objects, methods, and layered services).

---

## Features

- **Customer Management:** Create and view customers with input validation (name, email, 10-digit Indian mobile number) and unique email/phone checks.
- **Product Management:** Add and view products with exact decimal pricing (`Decimal` + PostgreSQL `NUMERIC`).
- **Billing Management:** Create multi-item bills with discount percentage (0–100%), view all bills, and inspect complete formatted invoices.
- **PostgreSQL Persistence:**
  - Auto-creates tables on startup (`CREATE TABLE IF NOT EXISTS`).
  - Atomic order creation (orders and line items save together inside one transaction with automatic rollback on failure).
  - Parameterized queries (`%s`) to protect against SQL injection.
  - Price & product name snapshots inside `order_items` so past invoices stay accurate even if product details change later.

---

## Project Structure

```text
customer_order_billing_app_postgres/
├── main.py                       # CLI menu and BillingApplication class
├── schema.sql                    # Standalone PostgreSQL schema reference
├── requirements.txt              # Python dependencies
├── .env.example                  # Template for database credentials
├── .gitignore                    # Ignores .env, __pycache__, virtual envs
├── models/
│   ├── customer.py               # Customer model
│   ├── product.py                # Product model
│   ├── order_item.py             # OrderItem model
│   └── order.py                  # Order model & invoice formatting
├── services/
│   ├── customer_service.py       # Customer business logic
│   ├── product_service.py        # Product business logic
│   └── billing_service.py        # Order/billing business logic & validation
├── storage/
│   ├── postgres_storage.py       # Active PostgreSQL storage layer (psycopg v3)
│   └── memory_storage.py         # Original in-memory storage (kept as reference)
└── utils/
    └── input_helper.py           # CLI input validation helpers (regex, Decimal, int)
```

---

## Database Schema

| Table | Primary Key | Starting ID | Notes |
|---|---|---|---|
| `customers` | `customer_id` | `1001` | `email` and `phone` are `UNIQUE` |
| `products` | `product_id` | `2001` | `price NUMERIC(10, 2) CHECK (price > 0)` |
| `orders` | `order_id` | `5001` | Foreign key to `customers(customer_id)` |
| `order_items` | `order_item_id` | `1` | Foreign keys to `orders` (`ON DELETE CASCADE`) and `products`; stores name & price snapshots |

You can also inspect [schema.sql](schema.sql) for the exact SQL definitions.

---

## Setup & How to Run

### 1. Prerequisites
- Python **3.10+** (tested on Python 3.13)
- PostgreSQL installed and running locally

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Create the PostgreSQL Database
Using `psql`:
```bash
psql -U postgres -c "CREATE DATABASE billing_db;"
```
*(Or create a database named `billing_db` via pgAdmin.)*

### 4. Configure Environment Variables
Copy `.env.example` to `.env` and update your PostgreSQL password (and other fields if different):

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=billing_db
DB_USER=postgres
DB_PASSWORD=your_password_here
```

> **Note:** Never commit `.env` to Git. It is already listed in `.gitignore`.

### 5. Run the Application
```bash
python main.py
```

The required tables are created automatically when the application starts.
