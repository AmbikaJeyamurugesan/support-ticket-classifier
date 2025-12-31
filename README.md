# 🚀 Support Ticket Classification System

A **Django REST API** that automatically classifies customer support tickets using **Machine Learning**, secured with **JWT authentication**, backed by **MySQL**, and tested with **pytest**.

---

## 🧠 Why This Project?
This project showcases:

* Clean Django REST architecture
* JWT-based authentication
* Practical ML usage inside backend services
* MySQL integration (phpMyAdmin compatible)
* Centralized logging
* Automated testing with pytest
* Swagger API documentation

---

## 🛠️ Tech Stack

* **Backend:** Django, Django REST Framework
* **Authentication:** JWT
* **Database:** MySQL
* **Machine Learning:** Scikit-learn
* **Testing:** Pytest, pytest-django
* **API Docs:** Swagger (drf-yasg)

---

## 🔐 Authentication (JWT)

### Register User

```
POST /api/auth/register/
```

### Login

```
POST /api/auth/login/
```

Returns:

```json
{
  "access": "<jwt_token>",
  "refresh": "<refresh_token>"
}
```

Use token in headers:

```
Authorization: Bearer <access_token>
```

---

## 🎫 Ticket API (ML-Powered)

### Create Ticket

```
POST /api/tickets/
```

Request:

```json
{
  "title": "Payment issue",
  "description": "Money deducted but order failed"
}
```

Response:

```json
{
  "id": 1,
  "title": "Payment issue",
  "category": "Billing",
  "confidence": 0.87
}
```

📌 Ticket category is **automatically predicted** using an ML model.

---

## 🤖 Machine Learning Overview

* Algorithm: **TF-IDF + Logistic Regression**
* Model trained offline using sample ticket data
* Saved using `joblib`
* Loaded once and reused for predictions

### Categories

* Billing
* Technical
* Account
* General

ML logic is isolated in a **service layer**, following clean architecture principles.

---

## 📊 Analytics

### Ticket Statistics

```
GET /api/tickets/stats/
```

Returns count of tickets grouped by category.

---

## 📘 Swagger API Docs

Interactive API documentation:

```
http://127.0.0.1:8000/swagger/
```

---

## 🧪 Testing

Tests are written using **pytest**.

Run tests:

```bash
pytest
```

### Covered Areas

* Authentication & permissions
* Ticket creation
* ML prediction correctness

---

## 🪵 Logging

Application logs are written to:

```
logs/app.log
```

Logs include:

* API requests
* Errors
* ML prediction flow

---

## 🛢️ Database Setup (MySQL)

Create database in phpMyAdmin:

```
support_system
```

Update `settings.py` with your MySQL credentials.

Run migrations:

```bash
python manage.py makemigrations
python manage.py migrate
```

---

## ▶️ Run Project Locally

```bash
python manage.py runserver
```

---

## 👤 Author

**Ambika**
Python Backend Developer | Django | REST APIs | Machine Learning
