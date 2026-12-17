from werkzeug.security import check_password_hash
from flask import (
    Blueprint,
    request,
    session,
    render_template,
    redirect,
    url_for
)
from database import (
    check_if_user_exists_with,
    add_staff_member,
    fetch_all_from,
    add_computer,
    add_ticket,
    delete_ticket
)

routes = Blueprint("routes", __name__)


@routes.route("/", methods=["POST", "GET"])
def index():
    # redirect to staff page if user is already logged in
    if "username" in session:
        return redirect(url_for("routes.staff"))

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = check_if_user_exists_with(username)

        # check if user exists and password is correct
        if user and check_password_hash(user["password_hash"], password):

            # put user in session and redirect to staff page
            session["username"] = user["username"]
            return redirect(url_for("routes.staff"))

    # otherwise, render index.html
    return render_template("index.html")


@routes.route("/staff", methods=["POST", "GET"])
def staff():
    # redirect to login if user is not logged in
    if "username" not in session:
        return redirect(url_for("routes.index"))

    if request.method == "POST":
        first_name = request.form["first_name"]
        last_name = request.form["last_name"]
        email = request.form["email"]

        add_staff_member(first_name, last_name, email)

    # supply data to be displayed via function
    return render_template("staff.html", staff=fetch_all_from("staff"))


@routes.route("/computers", methods=["POST", "GET"])
def computers():
    # redirect to login if user is not logged in
    if "username" not in session:
        return redirect(url_for("routes.index"))

    if request.method == "POST":
        device_name = request.form["device_name"]
        service_tag = request.form["service_tag"]
        make = request.form["make"]
        model = request.form["model"]

        add_computer(device_name, service_tag, make, model)

    # supply data to be displayed via function
    return render_template("computers.html", computers=fetch_all_from("computers"))


@routes.route("/tickets", methods=["POST", "GET"])
def tickets():
    # redirect to login if user is not logged in
    if "username" not in session:
        return redirect(url_for("routes.index"))

    if request.method == "POST":
        if request.form["action"] == "delete":
            ticket_id = request.form["ticket_id"]
            delete_ticket(ticket_id)
        else:
            issue = request.form["issue"]
            staff_id = request.form["staff_id"]
            computer_id = request.form["computer_id"]

            add_ticket(staff_id, computer_id, issue)

    # supply data to be displayed via function
    return render_template(
        "tickets.html",
        tickets=fetch_all_from("tickets"),
        staff=fetch_all_from("staff"),
        computers=fetch_all_from("computers")
    )
