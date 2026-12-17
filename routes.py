import sqlite3

from flask import Blueprint, request, session, render_template, redirect, url_for, flash
from werkzeug.security import check_password_hash
from database import get_db_connection, fetch_all_from

routes = Blueprint('routes', __name__)


@routes.route('/', methods=['POST', 'GET'])
def index():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        connection = get_db_connection()

        user = connection.execute(
            """
            SELECT * FROM users
            WHERE username = ?
            """,
            (username,)
        ).fetchone()

        connection.close()

        if user and check_password_hash(user["password_hash"], password):
            session["username"] = user["username"]

            return redirect(url_for('routes.staff'))

        elif "username" in session:
            return redirect(url_for('routes.staff'))

    return render_template("index.html")


@routes.route("/staff", methods=['POST', 'GET'])
def staff():
    if "username" not in session:
        return redirect(url_for('routes.index'))

    if request.method == "POST":
        first_name = request.form['first_name']
        last_name = request.form['last_name']
        email = request.form['email']

        connection = get_db_connection()

        try:
            connection.execute(
                """
                INSERT INTO staff (first_name, last_name, email)
                VALUES (?, ?, ?)
                """,
                (first_name, last_name, email)
            )

            connection.commit()

            flash("Staff member added successfully", "success")

        except sqlite3.IntegrityError:
            flash("Staff member with the same email already exists", "error")

        finally:
            connection.close()

    return render_template("staff.html", staff=fetch_all_from("staff"))
