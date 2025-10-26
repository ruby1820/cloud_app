import sqlite3

# =========================
# Initialize database
# =========================
def init_db():
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()

    # Users table
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE,
                    email TEXT,
                    password TEXT,
                    role TEXT DEFAULT 'user'
                )''')

    # Hosting plans table
    c.execute('''CREATE TABLE IF NOT EXISTS hosting_plans (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT,
                    plan_name TEXT,
                    operating_system TEXT,
                    software TEXT,
                    hardware TEXT,
                    price REAL
                )''')

    # Create default admin account
    c.execute("SELECT * FROM users WHERE username = 'admin'")
    if not c.fetchone():
        c.execute("INSERT INTO users (username, email, password, role) VALUES (?, ?, ?, ?)", 
                  ('admin', 'admin@cloudapp.com', 'admin123', 'admin'))
        print("✅ Default admin created: admin / admin123")

    conn.commit()
    conn.close()


# -------------------------
# Users
# -------------------------
def register_user(username, email, password):
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    try:
        c.execute("INSERT INTO users (username, email, password, role) VALUES (?, ?, ?, 'user')", 
                  (username, email, password))
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        return False
    finally:
        conn.close()


def login_user(username, password):
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    c.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = c.fetchone()
    conn.close()
    return user


def get_user_role(username):
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    c.execute("SELECT role FROM users WHERE username = ?", (username,))
    role = c.fetchone()
    conn.close()
    return role[0] if role else None


def get_all_users():
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    c.execute("SELECT username, email, role FROM users")
    users = c.fetchall()
    conn.close()
    return users


def update_user_role(username, new_role):
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    c.execute("UPDATE users SET role = ? WHERE username = ?", (new_role, username))
    conn.commit()
    conn.close()


def delete_user(username):
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    c.execute("DELETE FROM users WHERE username = ?", (username,))
    c.execute("DELETE FROM hosting_plans WHERE username = ?", (username,))
    conn.commit()
    conn.close()


# -------------------------
# Hosting plans
# -------------------------
def add_hosting_plan(username, plan_name, operating_system, software, hardware, price):
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    software_str = ", ".join(software)
    c.execute("""INSERT INTO hosting_plans 
                 (username, plan_name, operating_system, software, hardware, price)
                 VALUES (?, ?, ?, ?, ?, ?)""",
              (username, plan_name, operating_system, software_str, hardware, price))
    conn.commit()
    conn.close()


def get_user_plans(username):
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    c.execute("""SELECT id, plan_name, operating_system, software, hardware, price 
                 FROM hosting_plans WHERE username = ?""", (username,))
    plans = c.fetchall()
    conn.close()
    return plans


def update_hosting_plan(plan_id, plan_name, operating_system, software, hardware, price):
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    software_str = ", ".join(software)
    c.execute("""UPDATE hosting_plans 
                 SET plan_name=?, operating_system=?, software=?, hardware=?, price=? 
                 WHERE id=?""",
              (plan_name, operating_system, software_str, hardware, price, plan_id))
    conn.commit()
    conn.close()


def delete_hosting_plan(plan_id):
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    c.execute("DELETE FROM hosting_plans WHERE id=?", (plan_id,))
    conn.commit()
    conn.close()


def get_all_plans():
    conn = sqlite3.connect("data/users.db")
    c = conn.cursor()
    c.execute("""SELECT id, username, plan_name, operating_system, software, hardware, price 
                 FROM hosting_plans""")
    plans = c.fetchall()
    conn.close()
    return plans


# Initialize DB
init_db()
