from flask import Flask
from routes import routes

app = Flask(__name__)
app.register_blueprint(routes)
app.secret_key = "123" # needed so that successful logins work

if __name__ == "__main__": # makes sure the app only runs when executed directly
    app.run(debug=True)
