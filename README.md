# QuickDesk 🗂️
**Plan • Organize • Achieve**
> Your Space. Your Productivity.

A full-featured productivity web app built with Flask featuring tasks, notes, resource links, a live dashboard, and a login system.

---

## 📁 Project Structure

```
quickdesk/
├── app.py                  # Flask application (all routes)
├── requirements.txt        # Python dependencies
├── static/
│   ├── style.css           # Full CSS stylesheet
│   └── logo.png            # QuickDesk logo
└── templates/
    ├── auth.html           # Login / Register page
    └── index.html          # Main dashboard
```

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
```
http://127.0.0.1:5000/
```

Register an account, log in, and start using your desk!

---

## 🗃️ Connect to MySQL

### Step 1 — Create the database
Run these SQL commands in MySQL:

```sql
CREATE DATABASE quickdesk;
USE quickdesk;

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(256) NOT NULL
);

CREATE TABLE tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    task TEXT,
    completed BOOLEAN DEFAULT FALSE
);

CREATE TABLE notes (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    note TEXT
);

CREATE TABLE links (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100),
    url TEXT,
    label VARCHAR(200)
);
```

### Step 2 — Update app.py
Uncomment the MySQL section at the top of `app.py`:

```python
import mysql.connector

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="YOUR_USER",
        password="YOUR_PASSWORD",
        database="quickdesk"
    )
```

Then replace the in-memory store calls (e.g., `tasks.append(...)`) with SQL INSERT/SELECT/DELETE queries using `get_db()`.

---

## 🔐 Login System

The app already includes:
- **Registration** at `/register`
- **Login** at `/login`
- **Logout** at `/logout`
- Password hashing with SHA-256
- Session-based authentication
- `@login_required` decorator protecting all routes

For production, switch to `bcrypt` for password hashing:
```bash
pip install bcrypt
```

```python
import bcrypt
hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
bcrypt.checkpw(password.encode(), hashed)
```

---

## ☁️ Deploy Online

### Option A — Render (Free, Recommended)
1. Push your project to GitHub
2. Go to [render.com](https://render.com) → New → Web Service
3. Connect your GitHub repo
4. Set:
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn app:app`
5. Add environment variables (DB credentials, SECRET_KEY)
6. Click **Deploy** ✅

```bash
pip install gunicorn
echo "web: gunicorn app:app" > Procfile
```

### Option B — Railway
1. Install Railway CLI: `npm i -g @railway/cli`
2. `railway login && railway init && railway up`
3. Add MySQL plugin from Railway dashboard

### Option C — PythonAnywhere (Easy)
1. Sign up at [pythonanywhere.com](https://pythonanywhere.com)
2. Upload your files via the Files tab
3. Create a Web App → Flask → point to `app.py`
4. Configure your MySQL database in the Databases tab

---

## ✨ Features

| Feature | Status |
|---|---|
| Task management (add, complete, delete) | ✅ |
| Notes (add, delete, color-coded cards) | ✅ |
| Resource link saver | ✅ |
| Dashboard with stats & progress bar | ✅ |
| User login / register / logout | ✅ |
| Per-user data isolation | ✅ |
| Responsive sidebar layout | ✅ |
| MySQL-ready (instructions above) | 📋 |
| Online deployment (instructions above) | 📋 |

---

*QuickDesk — Your Space. Your Productivity.*
