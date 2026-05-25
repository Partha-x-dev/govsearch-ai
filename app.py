from flask import Flask, render_template, request, redirect, session

import sqlite3

from werkzeug.security import (
    generate_password_hash,
    check_password_hash
)

app = Flask(__name__)

app.secret_key = "secretkey"


@app.route("/", methods=["GET", "POST"])
def home():

    conn = sqlite3.connect("jobs.db")

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    results = []

    if request.method == "POST":

        search = request.form["search"]

        cursor.execute("""

        SELECT * FROM jobs
        WHERE category LIKE ?

        """,

        (
            "%" + search + "%",
        ))

        results = cursor.fetchall()

    conn.close()

    return render_template(
        "index.html",
        results=results
    )


# REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form["username"]

        email = request.form["email"]

        password = request.form["password"]

        hashed_password = generate_password_hash(password)

        conn = sqlite3.connect("jobs.db")

        cursor = conn.cursor()

        cursor.execute("""

        INSERT INTO users
        (
            username,
            email,
            password
        )

        VALUES (?, ?, ?)

        """,

        (
            username,
            email,
            hashed_password
        ))

        conn.commit()

        conn.close()

        return redirect("/login")

    return render_template("register.html")


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]

        password = request.form["password"]

        conn = sqlite3.connect("jobs.db")

        conn.row_factory = sqlite3.Row

        cursor = conn.cursor()

        cursor.execute("""

        SELECT * FROM users
        WHERE email=?

        """,

        (
            email,
        ))

        user = cursor.fetchone()

        conn.close()

        if user:

            if check_password_hash(
                user["password"],
                password
            ):

                session["user_id"] = user["id"]

                return redirect("/")

    return render_template("login.html")


# LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/")


# SAVE JOB
@app.route("/save-job/<int:job_id>")
def save_job(job_id):

    if "user_id" not in session:

        return redirect("/login")

    conn = sqlite3.connect("jobs.db")

    cursor = conn.cursor()

    cursor.execute("""

    INSERT INTO saved_jobs
    (
        user_id,
        job_id
    )

    VALUES (?, ?)

    """,

    (
        session["user_id"],
        job_id
    ))

    conn.commit()

    conn.close()

    return redirect("/")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:

        return redirect("/login")

    conn = sqlite3.connect("jobs.db")

    conn.row_factory = sqlite3.Row

    cursor = conn.cursor()

    cursor.execute("""

    SELECT jobs.*

    FROM jobs

    JOIN saved_jobs

    ON jobs.id = saved_jobs.job_id

    WHERE saved_jobs.user_id=?

    """,

    (
        session["user_id"],
    ))

    jobs = cursor.fetchall()

    conn.close()

    return render_template(
        "dashboard.html",
        jobs=jobs
    )


if __name__ == "__main__":
    app.run(debug=True)