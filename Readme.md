<div align="center">

# 📚 Django REST API Framework

### 🚀 A Powerful Django REST API with JWT Authentication, Search, Filtering, Ordering, Pagination & Throttling

---

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Django](https://img.shields.io/badge/Django-4.x-darkgreen?style=for-the-badge&logo=django)
![DRF](https://img.shields.io/badge/Django_REST_Framework-red?style=for-the-badge)
![JWT](https://img.shields.io/badge/JWT-Authentication-orange?style=for-the-badge)
![SQLite](https://img.shields.io/badge/SQLite-Database-blue?style=for-the-badge)
![REST API](https://img.shields.io/badge/REST-API-success?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

# 📖 Project Overview

This project is a **RESTful API** built with **Django REST Framework (DRF)**.

It provides a clean and secure API for managing books with modern backend features including:

- 🔍 Search
- 📑 Filtering
- ↕️ Ordering
- 📄 Pagination
- 🔐 JWT Authentication
- 🚦 API Throttling
- 🛡️ Permission Control

The API is designed following REST principles and can easily be integrated with Web, Mobile or Desktop applications.

---

# ✨ Features

✅ JWT Authentication

✅ CRUD Operations

✅ Search by Title

✅ Filter by Author

✅ Order by Price

✅ Pagination

✅ API Throttling

✅ Secure Permissions

✅ RESTful API

---

# 🛠 Technology Stack

| Technology | Description |
|------------|-------------|
| Python | Programming Language |
| Django | Web Framework |
| Django REST Framework | REST API Development |
| Simple JWT | Authentication |
| SQLite | Database |
| Django ORM | Database Operations |
| REST API | Backend Architecture |

---

# 📂 Installation

Clone the repository

```bash
git clone https://github.com/your-username/your-repository.git
```

Go to project

```bash
cd your-project-folder
```

---

# 🐍 Virtual Environment Setup

Create Virtual Environment

```bash
python -m venv venv
```

Activate

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

# 📦 Package Installation

Install required packages

```bash
pip install django
```

```bash
pip install djangorestframework
```

```bash
pip install djangorestframework-simplejwt
```

```bash
pip install django-filter
```

Or

```bash
pip install -r requirements.txt
```

---

# 🗄 Database Migration

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

Create Superuser

```bash
python manage.py createsuperuser
```

---

# ▶️ Run Development Server

```bash
python manage.py runserver
```

Visit

```
http://127.0.0.1:8000/
```

---

# 📑 API Documentation

## Base URL

```
http://127.0.0.1:8000/api/
```

---

# 🔐 JWT Authentication Flow

### Step 1

Register a new account

```
POST /register/
```

> Replace the URL according to your project.

---

### Step 2

Login

```
POST /login/
```

Receive

```
Access Token

Refresh Token
```

---

### Step 3

Send Access Token

```
Authorization

Bearer YOUR_ACCESS_TOKEN
```

---

# 👤 Registration & Login

If you don't have an account,

Register first

↓

Login

↓

Receive JWT Token

↓

Access Protected APIs

---

# 🔑 Permissions

| Method | Permission |
|---------|------------|
| GET | AllowAny |
| POST | IsAuthenticated |
| PUT | IsAuthenticated |
| PATCH | IsAuthenticated |
| DELETE | IsAuthenticated |

---

# 🔍 Search Functionality

Search by Title

Query Parameter

```
title
```

Example

```
/api/books/?title=django
```

Internally this project uses

```
Q()
```

with

```
|
```

(Pipe Operator)

for searching.

---

# 🎯 Filter

Filter books by Author

Example

```
/api/books/?author=John
```

---

# ↕️ Ordering

Order books by Price

Query Parameter

```
order
```

Example

Ascending

```
/api/books/?order=price
```

Descending

```
/api/books/?order=-price
```

Uses

```python
.order_by()
```

---

# 📄 Pagination

Pagination is enabled.

Every page returns

```
2 Books
```

Example

```
?page=2
```

---

# 🚦 Throttling Configuration

| User Type | Requests |
|-----------|----------|
| Authenticated User | 50 Requests / Minute |
| Anonymous User | 20 Requests / Minute |

---

# 📌 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/books/` | Get All Books |
| GET | `/api/books/<id>/` | Get Single Book |
| POST | `/api/books/` | Create Book |
| PUT | `/api/books/<id>/` | Update Entire Book |
| PATCH | `/api/books/<id>/` | Partial Update |
| DELETE | `/api/books/<id>/` | Delete Book |

---

# 📬 Example Request

### Create Book

```http
POST /api/books/
Content-Type: application/json

{
  "title": "title",
  "author": "author",
  "price": 100
}
```

Response

```json
{
  "id":1,
  "title":"title",
  "author":"author",
  "price":"100.00",
  "published_date":"2026-07-08T12:50:33.721511Z"
}
```

---

### PATCH

```http
PATCH /api/books/5/

{
    "price":170
}
```

Response

```json
{
  "id":5,
  "title":"title",
  "author":"author",
  "price":"170.00",
  "published_date":"2026-07-08T12:50:33.721511Z"
}
```

---

# 📁 Project Structure

```
REST_API_Framework/
│
├── REST_MAIN/
│   ├── migrations/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── stabilizer.py
│   ├── tests.py
│   ├── views.py
│
├── db.sqlite3
├── manage.py
├── README.md 
└── requirements.txt
```

---

# 🚀 Future Improvements

- Swagger Documentation
- API Versioning
- Docker Support
- PostgreSQL
- Redis Cache
- Celery
- Unit Testing
- CI/CD Pipeline
- Production Deployment

---

# 👨‍💻 Author

## Developer Rayhan

Full Stack Developer

### Connect With Me

🌐 Portfolio


GitHub

```
https://github.com/iamdeveloperrayhan
```

LinkedIn

```
https://linkedin.com/in/iamdeveloperrayhan
```

Facebook

```
https://facebook.com/iamdeveloperrayhan
```

Email

```
iamdeveloperrayhan@gmail.com
```

---

# ⭐ Support

If you like this project,

⭐ Star this repository

Fork it

Share it

---

# 📄 License

This project is licensed under the MIT License.