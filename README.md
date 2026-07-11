# 🔐 Django Authentication Web Application

A modern and secure **Django Authentication Web Application** developed as part of my **Python Development Internship** at **Codveda Technologies**.

The application provides a complete authentication system with user registration, login, logout, password reset, role-based access control, and a responsive Bootstrap user interface with modern animations.

---

## ✨ Features

### 👤 Authentication
- User Registration
- User Login
- User Logout
- Password Reset via Email (Console Backend)
- Secure Password Hashing using Django Authentication

### 🔒 User Roles & Permissions
- Administrator Role
- Regular User Role
- Role-Based Dashboard
- Permission-Based Access Control
- Protected Dashboard using `login_required`

### 🎨 User Interface
- Responsive Bootstrap 5 Design
- Animated Gradient Background
- Glassmorphism UI
- Floating Background Animations
- Professional Dashboard
- Modern Navigation Bar

### 🛡 Security
- Django Built-in Authentication System
- CSRF Protection
- Session Management
- Secure Password Storage
- Protected Routes

---

# 🛠 Technologies Used

- Python 3
- Django
- Bootstrap 5
- HTML5
- CSS3
- SQLite3

---

# 📂 Project Structure

```text
Django_Authentication_App/
│
├── authentication/
├── config/
├── templates/
│   ├── home.html
│   ├── register.html
│   ├── login.html
│   ├── dashboard.html
│   ├── logout.html
│   ├── password_reset.html
│   ├── password_reset_done.html
│   ├── password_reset_confirm.html
│   └── password_reset_complete.html
│
├── screenshots/
│   ├── Home_Page.png
│   ├── Register_Page.png
│   ├── Login_Page.png
│   ├── Dashboard_Admin.png
│   ├── Dashboard_User.png
│   ├── Forgot_Password.png
│   ├── Password_Reset_Email.png
│   └── Logout_Page.png
│
├── manage.py
├── db.sqlite3
├── README.md
└── .gitignore
```

---

# 🚀 Installation

## Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/Django_Authentication_App.git
```

---

## Navigate to the Project Folder

```bash
cd Django_Authentication_App
```

---

## Install Dependencies

```bash
pip install django
```

---

## Apply Database Migrations

```bash
python manage.py migrate
```

---

## Create an Administrator (Optional)

```bash
python manage.py createsuperuser
```

---

## Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000/
```

---

# 📸 Application Screenshots

## 🏠 Home Page

![Home](screenshots/Home_Page.png)

---

## 📝 Registration Page

![Register](screenshots/Register_Page.png)

---

## 🔑 Login Page

![Login](screenshots/Login_Page.png)

---

## 👑 Admin Dashboard

![Admin Dashboard](screenshots/Dashboard_Admin.png)

---

## 👤 User Dashboard

![User Dashboard](screenshots/Dashboard_User.png)

---

## 🔐 Forgot Password

![Forgot Password](screenshots/Forgot_Password.png)

---

## 📧 Password Reset Email

![Password Reset](screenshots/Password_Reset_Email.png)

---

## 👋 Logout Page

![Logout](screenshots/Logout_Page.png)

---

# 🔄 Authentication Flow

```text
Home
   │
   ▼
Register
   │
   ▼
Login
   │
   ▼
Dashboard
   │
   ├── Admin Dashboard
   │
   └── User Dashboard
   │
   ▼
Logout
```

---

# 📚 Internship Information

**Internship:** Python Development Internship

**Organization:** Codveda Technologies

**Level:** Level 3

**Project:** Django Authentication Web Application

---

# 👨‍💻 Author

**Golla Ramesh Karthik Dheeraj**

Python Developer

GitHub: https://github.com/karthikdheeraj12-bot

---

# ⭐ Acknowledgements

- Codveda Technologies
- Django Documentation
- Bootstrap Documentation

---

## 📄 License

This project is developed for educational and internship purposes.