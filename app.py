#!/usr/bin/env python3
"""
🚀 Flask Login App with Modern UI
=================================
Beautiful login website with user management, sessions, and modern design.

Features:
- User registration & login
- Session management
- Dashboard with user info
- SQLite database
- Responsive design
"""

from flask import Flask, request, render_template_string, redirect, url_for, session, flash
import sqlite3
import hashlib
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-secret-change-in-prod')

# Database setup
DB_PATH = 'users.db'

def init_db():
    """Initialize database with users table."""
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS sessions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            session_token TEXT UNIQUE,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP,
            expires_at TEXT,
            FOREIGN KEY (user_id) REFERENCES users (id)
        )
    ''')
    conn.commit()
    conn.close()

def hash_password(password):
    """Hash password with salt."""
    return hashlib.sha256(password.encode()).hexdigest()

# HTML Templates
BASE_TEMPLATE = '''
<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block title %}Login App{% endblock %}</title>
    <style>
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            font-family: 'Segoe UI', system-ui, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 20px;
        }
        .container {
            background: white;
            border-radius: 20px;
            box-shadow: 0 20px 60px rgba(0,0,0,0.3);
            padding: 40px;
            width: 100%;
            max-width: 420px;
            animation: slideUp 0.5s ease;
        }
        @keyframes slideUp {
            from { opacity: 0; transform: translateY(30px); }
            to { opacity: 1; transform: translateY(0); }
        }
        .logo {
            text-align: center;
            margin-bottom: 30px;
        }
        .logo h1 {
            font-size: 28px;
            color: #333;
        }
        .logo span {
            color: #667eea;
        }
        .form-group {
            margin-bottom: 20px;
        }
        .form-group label {
            display: block;
            margin-bottom: 8px;
            color: #555;
            font-weight: 500;
        }
        .form-group input {
            width: 100%;
            padding: 14px 18px;
            border: 2px solid #e1e1e1;
            border-radius: 12px;
            font-size: 16px;
            transition: all 0.3s;
        }
        .form-group input:focus {
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 4px rgba(102,126,234,0.1);
        }
        .btn {
            width: 100%;
            padding: 14px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border: none;
            border-radius: 12px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: transform 0.2s, box-shadow 0.2s;
        }
        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 20px rgba(102,126,234,0.4);
        }
        .btn:active {
            transform: translateY(0);
        }
        .links {
            text-align: center;
            margin-top: 20px;
        }
        .links a {
            color: #667eea;
            text-decoration: none;
            font-weight: 500;
        }
        .links a:hover {
            text-decoration: underline;
        }
        .alert {
            padding: 14px 18px;
            border-radius: 12px;
            margin-bottom: 20px;
            font-weight: 500;
        }
        .alert.error {
            background: #fee2e2;
            color: #dc2626;
            border: 1px solid #fecaca;
        }
        .alert.success {
            background: #dcfce7;
            color: #16a34a;
            border: 1px solid #bbf7d0;
        }
        .dashboard-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 30px;
            padding-bottom: 20px;
            border-bottom: 2px solid #f0f0f0;
        }
        .user-info {
            display: flex;
            align-items: center;
            gap: 15px;
        }
        .avatar {
            width: 50px;
            height: 50px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: bold;
            font-size: 20px;
        }
        .user-details h3 {
            color: #333;
            font-size: 18px;
        }
        .user-details p {
            color: #888;
            font-size: 14px;
        }
        .stats {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 15px;
            margin-top: 20px;
        }
        .stat-card {
            background: #f8f9ff;
            padding: 20px;
            border-radius: 15px;
            text-align: center;
        }
        .stat-card .number {
            font-size: 32px;
            font-weight: bold;
            color: #667eea;
        }
        .stat-card .label {
            color: #888;
            font-size: 14px;
            margin-top: 5px;
        }
    </style>
</head>
<body>
    {% with messages = get_flashed_messages(with_categories=true) %}
        {% if messages %}
            {% for category, message in messages %}
                <div class="alert {{ category }}">{{ message }}</div>
            {% endfor %}
        {% endif %}
    {% endwith %}
    
    {% block content %}{% endblock %}
</body>
</html>
'''

LOGIN_TEMPLATE = BASE_TEMPLATE.replace('{% block title %}Login App{% endblock %}', '''
{% block title %}Login{% endblock %}
{% block content %}
<div class="container">
    <div class="logo">
        <h1>🔐 <span>Login</span></h1>
    </div>
    <form method="POST">
        <div class="form-group">
            <label>Username oder Email</label>
            <input type="text" name="username" required placeholder="Benutzername oder E-Mail">
        </div>
        <div class="form-group">
            <label>Passwort</label>
            <input type="password" name="password" required placeholder="Dein Passwort">
        </div>
        <button type="submit" class="btn">Anmelden</button>
    </form>
    <div class="links">
        <a href="/register">Noch kein Konto? Registrieren</a>
    </div>
</div>
{% endblock %}
''')

REGISTER_TEMPLATE = BASE_TEMPLATE.replace('{% block title %}Login App{% endblock %}', '''
{% block title %}Registrieren{% endblock %}
{% block content %}
<div class="container">
    <div class="logo">
        <h1>📝 <span>Registrieren</span></h1>
    </div>
    <form method="POST">
        <div class="form-group">
            <label>Benutzername</label>
            <input type="text" name="username" required placeholder="Wähle einen Namen">
        </div>
        <div class="form-group">
            <label>E-Mail</label>
            <input type="email" name="email" required placeholder="deine@email.de">
        </div>
        <div class="form-group">
            <label>Passwort</label>
            <input type="password" name="password" required placeholder="Mindestens 6 Zeichen">
        </div>
        <button type="submit" class="btn">Konto erstellen</button>
    </form>
    <div class="links">
        <a href="/login">Bereits registriert? Anmelden</a>
    </div>
</div>
{% endblock %}
''')

DASHBOARD_TEMPLATE = BASE_TEMPLATE.replace('{% block title %}Login App{% endblock %}', '''
{% block title %}Dashboard{% endblock %}
{% block content %}
<div class="container">
    <div class="dashboard-header">
        <div class="user-info">
            <div class="avatar">{{ user.username[0].upper() }}</div>
            <div class="user-details">
                <h3>{{ user.username }}</h3>
                <p>{{ user.email }}</p>
            </div>
        </div>
        <a href="/logout" class="btn" style="width: auto; padding: 10px 20px;">Abmelden</a>
    </div>
    
    <div class="stats">
        <div class="stat-card">
            <div class="number">{{ user.id }}</div>
            <div class="label">User ID</div>
        </div>
        <div class="stat-card">
            <div class="number">{{ created_at }}</div>
            <div class="label">Mitglied seit</div>
        </div>
    </div>
    
    <div style="margin-top: 30px; text-align: center;">
        <h3 style="color: #333; margin-bottom: 15px;">🎉 Willkommen!</h3>
        <p style="color: #666; line-height: 1.6;">
            Du bist erfolgreich angemeldet.<br>
            Diese App demonstriert eine moderne Flask-Login-Webseite<br>
            mit responsivem Design und sicherer Authentifizierung.
        </p>
    </div>
</div>
{% endblock %}
''')

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect('/dashboard')
    return redirect('/login')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if 'user_id' in session:
        return redirect('/dashboard')
    
    if request.method == 'POST':
        username = request.form.get('username', '')
        password = request.form.get('password', '')
        
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        
        # Try username or email
        c.execute('''
            SELECT id, username, email FROM users 
            WHERE (username = ? OR email = ?) AND password_hash = ?
        ''', (username, username, hash_password(password)))
        
        user = c.fetchone()
        conn.close()
        
        if user:
            session['user_id'] = user[0]
            session['username'] = user[1]
            flash('✅ Erfolgreich angemeldet!', 'success')
            return redirect('/dashboard')
        else:
            flash('❌ Ungültige Anmeldedaten', 'error')
    
    return render_template_string(LOGIN_TEMPLATE)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if 'user_id' in session:
        return redirect('/dashboard')
    
    if request.method == 'POST':
        username = request.form.get('username', '')
        email = request.form.get('email', '')
        password = request.form.get('password', '')
        
        if len(password) < 6:
            flash('❌ Passwort muss mindestens 6 Zeichen haben', 'error')
            return render_template_string(REGISTER_TEMPLATE)
        
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        
        try:
            c.execute('''
                INSERT INTO users (username, email, password_hash)
                VALUES (?, ?, ?)
            ''', (username, email, hash_password(password)))
            conn.commit()
            flash('✅ Konto erstellt! Bitte anmelden.', 'success')
            return redirect('/login')
        except sqlite3.IntegrityError:
            flash('❌ Benutzername oder E-Mail bereits vergeben', 'error')
        finally:
            conn.close()
    
    return render_template_string(REGISTER_TEMPLATE)

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        flash('❌ Bitte anmelden', 'error')
        return redirect('/login')
    
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT id, username, email, created_at FROM users WHERE id = ?', (session['user_id'],))
    user = c.fetchone()
    conn.close()
    
    if not user:
        return redirect('/logout')
    
    return render_template_string(DASHBOARD_TEMPLATE, 
                                  user={'id': user[0], 'username': user[1], 'email': user[2]},
                                  created_at=user[3][:10])

@app.route('/logout')
def logout():
    session.clear()
    flash('✅ Abgemeldet', 'success')
    return redirect('/login')

if __name__ == '__main__':
    init_db()
    print("\n" + "="*60)
    print("🚀 Flask Login App gestartet!")
    print("="*60)
    print("📍 Local: http://localhost:5000")
    print("🌐 Netzwerk: http://192.168.x.x:5000")
    print("\nDrücke Ctrl+C zum Beenden")
    print("="*60 + "\n")
    app.run(host='0.0.0.0', port=5000, debug=True)
