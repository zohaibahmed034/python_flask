from flask import Flask, render_template, request
import mysql.connector
from datetime import date

app = Flask(__name__)

# -------------------- HOME PAGE --------------------
myhome = """
<!DOCTYPE html>
<html>
<head>
    <title>Home Page</title>
</head>
<body style="text-align:center;">
    <h1>HOME PAGE</h1>
    <a href="/trainer">Go to Trainer Form</a>
</body>
</html>
"""

@app.route("/")
def get_home():
    return myhome


# -------------------- TRAINER FORM PAGE (GET only) --------------------
@app.route("/trainer", methods=["GET","POST"])
def trainer():
    return render_template("trainer_details.html")


# -------------------- FORM SUBMIT ROUTE (POST) --------------------
@app.route("/trainer_create", methods=["POST","GET"])
def trainer_create():

    # Get data from form
    fname = request.form['fname']
    lname = request.form['lname']
    design = request.form['design']
    course = request.form['course']
    cdate = date.today()

    # ----- Connect to MySQL -----
    conn = mysql.connector.connect(
	host="localhost",
        user="root",
        password="YourPasswordHere",
        database="trainer_db"    )

    cursor = conn.cursor()

    sql = "INSERT INTO trainer_details (fname, lname, design, course, datetime) VALUES (%s, %s, %s, %s, %s)"
    val = (fname, lname, design, course, cdate)

    cursor.execute(sql, val)
    conn.commit()

    cursor.close()
    conn.close()

    return "<h2>Trainer Saved Successfully!</h2> <a href='/trainer'>Back</a>"


# -------------------- RUN SERVER --------------------
if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)

