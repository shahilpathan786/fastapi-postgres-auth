<div align="center">

# 🔐 SecureAuth API

### A Production-Ready Authentication Backend

*Built with FastAPI · PostgreSQL · Argon2 · JWT*

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-009688?style=for-the-badge&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-Latest-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)](https://postgresql.org)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## 📖 Overview

A secure, production-ready **User Authentication System** built with FastAPI and PostgreSQL. This backend implements industry-standard security practices — using **Argon2id** for cryptographic password hashing and **JWT** for stateless session authorization, with database migrations managed seamlessly via **Alembic**.

---

## ✨ Features

| Feature | Description |
|---|---|
| 🆕 **User Registration** | Unique email validation with Argon2id password hashing |
| 🔑 **User Login** | Credential validation returning a signed, time-bound JWT |
| 🛡️ **Protected Routes** | FastAPI dependency injection for token-based authorization |
| 🗄️ **DB Migrations** | Structured schema version control via Alembic |
| 📄 **API Docs** | Auto-generated Swagger UI (`/docs`) and ReDoc (`/redoc`) |

---

## 🛠️ Tech Stack

```
FastAPI          →  Web framework & async API layer
PostgreSQL       →  Relational database
SQLAlchemy       →  ORM & database session management
Alembic          →  Database migration engine
Argon2-cffi      →  Password Hashing Competition winner (memory-hard)
PyJWT            →  JWT encoding, decoding & verification
python-dotenv    →  Environment variable management
Uvicorn          →  ASGI server
```

---

## 📁 Project Structure

```
.
├── alembic/                  # Database migration scripts
│   └── versions/
├── app/
│   ├── api/
│   │   └── routes/
│   │       ├── auth.py       # /auth/signup, /auth/login
│   │       └── users.py      # /users/me (protected)
│   ├── core/
│   │   ├── config.py         # Settings & environment variables
│   │   └── security.py       # Argon2 hashing & JWT logic
│   ├── db/
│   │   ├── base.py           # SQLAlchemy declarative base
│   │   └── session.py        # Database session factory
│   └── models/
│       └── user.py           # User ORM model
├── .env.example              # Environment variable template
├── alembic.ini
├── main.py                   # App entry point
└── requirements.txt
```

---

## ⚙️ Getting Started

### Prerequisites

- Python **3.10+**
- A running **PostgreSQL** instance

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/your-repo-name.git
cd your-repo-name
```

### 2. Create & Activate a Virtual Environment

```bash
python -m venv venv

# macOS / Linux
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the example file and fill in your values:

```bash
cp .env.example .env
```

```ini
# .env
DATABASE_URL=postgresql://your_db_user:your_db_password@localhost:5432/your_db_name
SECRET_KEY=your_super_secret_jwt_signing_key_keep_it_safe
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

> ⚠️ **Never commit your `.env` file.** It is already listed in `.gitignore`.

### 5. Run Database Migrations

```bash
alembic upgrade head
```

### 6. Start the Server

```bash
uvicorn main:app --reload
```

The API will be live at **`http://127.0.0.1:8000`**

---

## 🛣️ API Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|:---:|
| `POST` | `/auth/signup` | Register a new user (Argon2 hashed password) | ❌ |
| `POST` | `/auth/login` | Authenticate and receive a JWT access token | ❌ |
| `GET` | `/users/me` | Retrieve the currently authenticated user | ✅ Bearer |

### Example: Signup

```bash
curl -X POST http://127.0.0.1:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "StrongPass123!"}'
```

### Example: Login

```bash
curl -X POST http://127.0.0.1:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "StrongPass123!"}'
```

### Example: Access Protected Route

```bash
curl -X GET http://127.0.0.1:8000/users/me \
  -H "Authorization: Bearer <your_access_token>"
```

---

## 🔒 Security Details

### Argon2id Password Hashing

Unlike legacy algorithms (MD5, SHA-256, bcrypt), **Argon2id** is the winner of the [Password Hashing Competition (PHC)](https://www.password-hashing.net/). It is memory-hard and computationally expensive, making it highly resistant to GPU and ASIC brute-force attacks.

```
Plain text password  →  argon2id(password + salt)  →  Stored hash
Login attempt        →  argon2id(attempt + salt)   →  Compared securely
```

### JWT Stateless Authorization

Upon successful login, users receive a signed access token containing their identity and an expiration timestamp. Protected routes decode and verify the cryptographic signature before granting access — no database lookup required per request.

```
Login success  →  JWT issued (signed with SECRET_KEY, expires in N minutes)
Request        →  Bearer token decoded & verified  →  Access granted / denied
```

---

## 🧪 Running Tests

```bash
pytest tests/ -v
```

---

## 📄 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">

Made with ❤️ by **Shahil Pathan**

</div>
