from werkzeug.security import generate_password_hash
from database import get_db_connection

username = input("Enter a username: ")

# ask for password until at least 8 characters long
password = input("Enter a password: ")
while len(password) < 8:
    print("Password must be at least 8 characters long")
    password = input("Enter a password: ")

password_hash = generate_password_hash(password)

connection = get_db_connection()

# create users table if it doesn't exist
connection.execute(
    """
    CREATE TABLE IF NOT EXISTS users (
        username TEXT NOT NULL,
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
    (username, password_hash)
)

# save changes to database and close connection for best practice
connection.commit()
connection.close()
