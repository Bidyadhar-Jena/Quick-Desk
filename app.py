from flask import Flask, render_template, request, redirect, url_for, session, flash
from functools import wraps
import os
import hashlib

app = Flask(__name__)
app.secret_key = os.urandom(24)

# ─────────────────────────────────────────────
# IN-MEMORY STORE (swap with MySQL — see below)
# ─────────────────────────────────────────────
users_db = {}          # username -> hashed_password
user_data  = {}        # username -> { tasks, notes, links }

# ─────────────────────────────────────────────
# MySQL SETUP (uncomment & fill in credentials)
# ─────────────────────────────────────────────
# import mysql.connector
#
# def get_db():
#     return mysql.connector.connect(
#         host="localhost",
#         user="your_mysql_user",
#         password="your_mysql_password",
#         database="quickdesk"
#     )
#
# SQL schema to run once in MySQL:
# CREATE DATABASE quickdesk;
# USE quickdesk;
# CREATE TABLE users (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     username VARCHAR(100) UNIQUE NOT NULL,
#     password_hash VARCHAR(256) NOT NULL
# );
# CREATE TABLE tasks (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     username VARCHAR(100),
#     task TEXT,
#     completed BOOLEAN DEFAULT FALSE
# );
# CREATE TABLE notes (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     username VARCHAR(100),
#     note TEXT
# );
# CREATE TABLE links (
#     id INT AUTO_INCREMENT PRIMARY KEY,
#     username VARCHAR(100),
#     url TEXT,
#     label VARCHAR(200)
# );

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if 'username' not in session:
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated

def get_user_store(username):
    if username not in user_data:
        user_data[username] = {"tasks": [], "notes": [], "links": []}
    return user_data[username]

# ─────────────────────────────────────────────
# AUTH ROUTES
# ─────────────────────────────────────────────
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        if username in users_db:
            flash('Username already exists.', 'error')
        elif not username or not password:
            flash('All fields are required.', 'error')
        else:
            users_db[username] = hash_password(password)
            flash('Account created! Please log in.', 'success')
            return redirect(url_for('login'))
    return render_template('auth.html', mode='register')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        if users_db.get(username) == hash_password(password):
            session['username'] = username
            return redirect(url_for('index'))
        flash('Invalid credentials.', 'error')
    return render_template('auth.html', mode='login')

@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

# ─────────────────────────────────────────────
# MAIN DASHBOARD
# ─────────────────────────────────────────────
@app.route('/')
@login_required
def index():
    store = get_user_store(session['username'])
    tasks  = store['tasks']
    notes  = store['notes']
    links  = store['links']
    total     = len(tasks)
    completed = sum(1 for t in tasks if t.get('done'))
    pending   = total - completed
    return render_template('index.html',
        username=session['username'],
        tasks=tasks, notes=notes, links=links,
        total=total, completed=completed, pending=pending)

# ─────────────────────────────────────────────
# TASK ROUTES
# ─────────────────────────────────────────────
@app.route('/add', methods=['POST'])
@login_required
def add():
    task_text = request.form['task'].strip()
    if task_text:
        get_user_store(session['username'])['tasks'].append(
            {'text': task_text, 'done': False}
        )
    return redirect('/')

@app.route('/toggle/<int:id>')
@login_required
def toggle(id):
    tasks = get_user_store(session['username'])['tasks']
    if 0 <= id < len(tasks):
        tasks[id]['done'] = not tasks[id]['done']
    return redirect('/')

@app.route('/delete/<int:id>')
@login_required
def delete(id):
    tasks = get_user_store(session['username'])['tasks']
    if 0 <= id < len(tasks):
        tasks.pop(id)
    return redirect('/')

# ─────────────────────────────────────────────
# NOTE ROUTES
# ─────────────────────────────────────────────
@app.route('/add_note', methods=['POST'])
@login_required
def add_note():
    note = request.form['note'].strip()
    if note:
        get_user_store(session['username'])['notes'].append(note)
    return redirect('/')

@app.route('/delete_note/<int:id>')
@login_required
def delete_note(id):
    notes = get_user_store(session['username'])['notes']
    if 0 <= id < len(notes):
        notes.pop(id)
    return redirect('/')

# ─────────────────────────────────────────────
# LINK ROUTES
# ─────────────────────────────────────────────
@app.route('/add_link', methods=['POST'])
@login_required
def add_link():
    url   = request.form['link'].strip()
    label = request.form.get('label', '').strip() or url
    if url:
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        get_user_store(session['username'])['links'].append(
            {'url': url, 'label': label}
        )
    return redirect('/')

@app.route('/delete_link/<int:id>')
@login_required
def delete_link(id):
    links = get_user_store(session['username'])['links']
    if 0 <= id < len(links):
        links.pop(id)
    return redirect('/')

# ─────────────────────────────────────────────
# RUN
# ─────────────────────────────────────────────
if __name__ == "__main__":
    app.run(debug=True)
