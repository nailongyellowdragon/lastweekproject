import os
from datetime import date

import psycopg2
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, url_for

load_dotenv()  # reads .env on my computer; Render sets its own variables

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ["SECRET_KEY"]
DATABASE_URL = os.environ["DATABASE_URL"]


@app.route("/")
def index():
    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    # newest booking first, so a new one shows up at the top
    cur.execute('SELECT check_in_date, check_out_date, booker_name, '
                'booked_rooms FROM "BookOrder" ORDER BY book_id DESC')
    data = cur.fetchall()
    cur.close()
    conn.close()
    return render_template("index.html", data=data)


@app.route("/book", methods=["POST"])
def book():
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    room = request.form.get("room", "").strip()

    if not name or not phone or not room:
        flash("Please fill in your name, phone and room.", "danger")
        return redirect(url_for("index"))

    try:
        check_in = date.fromisoformat(request.form.get("check_in", ""))
        check_out = date.fromisoformat(request.form.get("check_out", ""))
    except ValueError:
        flash("Please enter valid dates.", "danger")
        return redirect(url_for("index"))

    if check_out <= check_in:
        flash("Check-out date must be later than check-in date.", "danger")
        return redirect(url_for("index"))

    conn = psycopg2.connect(DATABASE_URL)
    cur = conn.cursor()
    # %s lets psycopg2 pass the values safely (no SQL injection)
    # booked_rooms is an array column, so the room goes in a list
    cur.execute('INSERT INTO "BookOrder" (check_in_date, check_out_date, '
                'booker_name, booker_phone, booked_rooms) '
                'VALUES (%s, %s, %s, %s, %s)',
                (check_in, check_out, name, phone, [room]))
    conn.commit()
    cur.close()
    conn.close()

    flash("Booking saved!", "success")
    return redirect(url_for("index"))
