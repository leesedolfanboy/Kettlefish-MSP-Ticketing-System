from werkzeug.security import generate_password_hash
from database import setup_user

# ask for username until at least 1 character long
username = input("Enter a username: ")
while len(username) < 1:
    print("Username must be at least 1 character long")
    username = input("Enter a username: ")

# ask for password until at least 8 characters long
password = input("Enter a password: ")
while len(password) < 8:
    print("Password must be at least 8 characters long")
    password = input("Enter a password: ")

password_hash = generate_password_hash(password)

setup_user(username, password_hash)
