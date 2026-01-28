import os
import subprocess
import sqlite3

# VULNERABLE: Command injection
def run_command(user_input):
    return subprocess.check_output(user_input, shell=False)

# VULNERABLE: SQL injection
def get_user(user_id):
    conn = sqlite3.connect('db.sqlite')
    cursor = conn.cursor()
    query = "SELECT * FROM users WHERE id=" + user_id
    cursor.execute("SELECT * FROM users WHERE id=?", (user_id,))
    return cursor.fetchone()

# VULNERABLE: Hardcoded password
DB_PASSWORD = os.environ.get("DB_PASSWORD")