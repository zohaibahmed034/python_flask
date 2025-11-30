from flask import Flask, render_template, request
import mysql.connector
from datetime import date

app = Flask(__name__)

# ---------------- DATABASE CONNECTION ----------------
def get_connection():
    return mysql.connector.connect(
	host="localhost",
        user="root",
        password="YourPasswordHere",
        database="trainer_db"
    )

# ---------------- HOME PAGE ----------------
@app.route("/")
def home():
    return "<h2>Welcome — <a href='/trainer'>Add Trainer</a> | <a href='/view'>View Trainers</a></h2>"

# ---------------- TRAINER FORM PAGE ----------------
@app.route("/trainer", methods=['GET', 'POST'])
def trainer():
    if request.method == "POST":
        fname = request.form['fname']
        lname = request.form['lname']
        design = request.form['design']
        course = request.form['course']
        cdate = date.today()

        conn = get_connection()
        cur = conn.cursor()

        sql = "INSERT INTO trainer_details (fname, lname, design, course, datetime) VALUES (%s, %s, %s, %s, %s)"
        val = (fname, lname, design, course, cdate)
        cur.execute(sql, val)

        conn.commit()
        cur.close()
        conn.close()

        return "<h3>Data Inserted Successfully! <a href='/view'>View Data</a></h3>"

    return render_template("trainer_details.html")

# ---------------- FETCH DATA PAGE ----------------
@app.route("/view")
def view_data():
    conn = get_connection()
    cur = conn.cursor(dictionary=True)

    cur.execute("SELECT * FROM trainer_details")
    data = cur.fetchall()

    cur.close()
    conn.close()

    return render_template("view_trainers.html", trainers=data)

# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
