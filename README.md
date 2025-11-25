#

# 🎬 Movie Booking API (Django + DRF + JWT)

A fully functional backend API for booking movie tickets using Django, Django REST Framework, and JWT Authentication.

## 🚀 Features

### 🔐 Authentication
- User Signup  
- User Login (JWT Tokens)  
- Token Refresh  

### 🎞 Movies & Shows
- List all movies  
- List shows for each movie  
- Seat availability  

### 🎫 Booking System
- Book seats  
- Prevent overbooking  
- Cancel bookings  
- View user bookings  

## 🏗 Tech Stack
- Django  
- Django REST Framework  
- SimpleJWT  
- SQLite  
- Python 3.x  

## 📁 Project Structure
movie_api/
│── movie_api/
│── movies/
│── db.sqlite3
│── manage.py
│── README.md

Always show details

## ⚙️ Setup Instructions

### 1️⃣ Create Virtual Environment


python -m venv venv
venv\Scripts\activate

Always show details

### 2️⃣ Install Dependencies


pip install -r requirements.txt

Always show details

### 3️⃣ Run Migrations


python manage.py makemigrations
python manage.py migrate

Always show details

### 4️⃣ Start Server


python manage.py runserver

Always show details

## 🔑 API Endpoints

### Authentication
| Method | URL | Description |
|-------|-----|-------------|
| POST | /signup/ | User signup |
| POST | /login/ | Get JWT tokens |
| POST | /token/refresh/ | Refresh token |

### Movies & Shows
| Method | URL | Description |
|-------|-----|-------------|
| GET | /api/movies/ | List all movies |
| GET | /api/movies/<movie_id>/shows/ | Shows for movie |

### Booking
| Method | URL | Description |
|-------|-----|-------------|
| POST | /api/shows/<id>/book/ | Book a seat |
| POST | /api/bookings/<id>/cancel/ | Cancel booking |
| GET | /api/my-bookings/ | View bookings |





