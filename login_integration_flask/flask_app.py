from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector

# --- Database Configuration ---
DB_CONFIG = {
    "host": "13.62.103.168",
    "user": "mysql_user",
    "password": "Admin123!",
    "database": "login-db"
}

app = Flask(__name__)
app.secret_key = 'a_very_secure_secret_key_for_this_app'

def get_db_connection():
    """Establish a connection to MySQL database."""
    try:
        conn = mysql.connector.connect(**DB_CONFIG)
        return conn
    except mysql.connector.Error as err:
        print(f"Error connecting to MySQL: {err}")
        return None

# --- Login Route ---
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db_connection()
        if conn is None:
            flash('Database connection failed. Please check server status.', 'error')
            return render_template('login_page.html')

        cursor = conn.cursor(buffered=True)
        query = "SELECT username FROM users WHERE username = %s AND password = %s"

        try:
            cursor.execute(query, (username, password))
            user = cursor.fetchone()
            if user:
                flash(f'Login successful! Welcome, {user[0]}', 'success')
                return redirect(url_for('home'))
            else:
                flash('Invalid username or password.', 'error')
                return render_template('login_page.html')
        except mysql.connector.Error as err:
            flash(f"A database error occurred: {err}", 'error')
            return render_template('login_page.html')
        finally:
            cursor.close()
            conn.close()
    return render_template('login_page.html')

# --- Home Page ---
@app.route('/home')
def home():
    return render_template('home.html')

# --- Custom 404 Page ---
@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404

if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=5000)
