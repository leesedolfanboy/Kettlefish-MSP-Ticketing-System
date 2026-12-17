import sqlite3
from flask import flash


def get_db_connection():
    connection = sqlite3.connect("DATABASE.db")
    connection.row_factory = sqlite3.Row

    connection.execute(
        "PRAGMA foreign_keys = ON"
    )

    return connection


def setup_user(username, hashed_password):
    connection = get_db_connection()

    # create users table if it doesn't exist
    connection.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            username TEXT PRIMARY KEY,
            password_hash TEXT NOT NULL
        )
        """
    )

    # insert new user into users table
    connection.execute(
        """
        INSERT INTO users (username, password_hash)
        VALUES (?, ?)
        """,
        (username, hashed_password)
    )

    # save changes to database and close connection for best practice
    connection.commit()
    connection.close()


def check_if_user_exists_with(username):
    connection = get_db_connection()

    try:
        return connection.execute(
            """
            SELECT * FROM users
            WHERE username = ?
            """,
            (username,)
        ).fetchone()
    finally:
        connection.close()


def add_staff_member(first_name, last_name, email):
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
        flash("Staff member with that email already exists", "error")
    finally:
        connection.close()


def fetch_all_from(table):
    connection = get_db_connection()

    try:
        return connection.execute(
            f"""
            SELECT * FROM {table}
            """
        ).fetchall()
    finally:
        connection.close()


def add_computer(device_name, service_tag, make, model):
    connection = get_db_connection()

    try:
        connection.execute(
            """
            INSERT INTO computers (device_name, service_tag, make, model)
            VALUES (?, ?, ?, ?)
            """,
            (device_name, service_tag, make, model)
        )

        connection.commit()

        flash("Computer added successfully", "success")
    except sqlite3.IntegrityError:
        flash("Computer with that service tag already exists", "error")
    finally:
        connection.close()


def add_ticket(staff_id, computer_id, issue):
    connection = get_db_connection()

    try:
        connection.execute(
            """
            INSERT INTO tickets (staff_id, computer_id, issue)
            VALUES (?, ?, ?)
            """,
            (staff_id, computer_id, issue)
        )

        connection.commit()

        flash("Ticket added successfully", "success")
    finally:
        connection.close()


def delete_ticket(ticket_id):
    connection = get_db_connection()

    try:
        connection.execute(
            """
            DELETE FROM tickets
            WHERE ticket_id = ?
            """,
            (ticket_id,)
        )
        connection.commit()
    finally:
        connection.close()
