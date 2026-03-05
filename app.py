from flask import Flask, render_template, redirect
import mysql.connector

app = Flask(__name__)


db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Veera@123",   
    database="slot_booking"
)

cursor = db.cursor(dictionary=True)


@app.route("/")
def home():
    cursor.execute("SELECT * FROM slots")
    slots = cursor.fetchall()
    return render_template("index.html", slots=slots)


@app.route("/book/<int:id>")
def book_slot(id):
    cursor.execute("UPDATE slots SET status='booked' WHERE id=%s", (id,))
    db.commit()
    return redirect("/")


@app.route("/booked")
def booked_slots():
    cursor.execute("SELECT * FROM slots WHERE status='booked'")
    slots = cursor.fetchall()
    return render_template("booked.html", slots=slots)

if __name__ == "__main__":
    app.run(debug=True)