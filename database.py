import sqlite3


def get_db_connection():
    connection = sqlite3.connect("DATABASE.db")
    connection.row_factory = sqlite3.Row
    return connection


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