# 🍋 Little Lemon API

A RESTful backend API built using **Django**, **Django REST Framework (DRF)**, and **Djoser** for the Little Lemon restaurant project.

This API supports role-based access for Admin, Manager, Delivery Crew, and Customers, along with menu, cart, and order management.

---

## 🚀 Features

### 👤 Authentication & Users
- User registration
- User login with token authentication
- Role-based access control (Admin, Manager, Delivery Crew, Customer)

### 🛠️ Admin Functionalities
- Add menu items
- Add categories
- Assign users to Manager group

### 👨‍💼 Manager Functionalities
- Update item of the day
- Assign users to delivery crew
- Assign orders to delivery crew

### 🚚 Delivery Crew Functionalities
- View assigned orders
- Update order status to delivered

### 🛒 Customer Functionalities
- Browse all categories
- Browse all menu items
- Filter menu items by category
- Pagination of menu items
- Sort menu items by price
- Add menu items to cart
- View cart items
- Place orders
- View their own orders

---

## 🛠️ Tech Stack

- Python
- Django
- Django REST Framework (DRF)
- Djoser (Authentication)
- SQLite (Database)

---

## 📁 Project Structure

LittleLemon/
│
├── LittleLemon/          # Project settings
├── LittleLemonAPI/       # Main API app
├── db.sqlite3            # Database (included for submission)
├── manage.py
├── notes.txt             # User credentials (included)
├── Pipfile
└── Pipfile.lock

---

## ⚙️ Installation & Setup

### 1. Clone the repository
git clone https://github.com/your-username/LittleLemon_API.git  
cd LittleLemon_API  

### 2. Create virtual environment
pipenv install  
pipenv shell  

### 3. Install dependencies
pip install django djangorestframework djoser  

### 4. Apply migrations
python manage.py migrate  

### 5. Run the server
python manage.py runserver  

---

## 🔐 Authentication

This API uses **Token Authentication**.

### Get Token
POST /auth/token/login/

### Use Token in Headers
Authorization: Token <your_token>

---

## 📌 Important Endpoints

| Endpoint | Method | Description |
|----------|--------|------------|
| /auth/users/ | POST | Register new user |
| /auth/token/login/ | POST | Login and get token |
| /menu-items/ | GET | View menu items |
| /menu-items/ | POST | Add menu item (Admin only) |
| /categories/ | GET | View categories |
| /cart/menu-items/ | GET/POST | Manage cart |
| /orders/ | GET/POST | Manage orders |

---

## 🧪 Testing

You can test the API using:
- Django Browsable API (browser)
- Postman
- Insomnia

---

## 📄 Notes

- `db.sqlite3` is included as required for assignment submission  
- All usernames and passwords are provided in `notes.txt`  

---

## 🎯 Learning Outcomes

- Build REST APIs using Django REST Framework  
- Implement authentication using Djoser  
- Apply role-based access control  
- Perform CRUD operations  
- Use pagination, filtering, and sorting  

---

## 👨‍💻 Author

Agam Kadakiya  

---

## ⭐ Acknowledgment

This project was developed as part of the **Meta Back-End Developer Course**.
