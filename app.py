import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
from database.db import get_db, init_db, seed_db

app = Flask(__name__)
app.secret_key = "spendly-dev-secret"

with app.app_context():
    init_db()
    seed_db()


def login_required():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("login"))
    return user_id


# ------------------------------------------------------------------ #
# Routes                                                              #
# ------------------------------------------------------------------ #

@app.route("/")
def landing():
    if session.get("user_id"):
        return redirect(url_for("profile"))
    return render_template("landing.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if session.get("user_id"):
        return redirect(url_for("landing"))

    if request.method == "GET":
        return render_template("register.html")

    name     = request.form.get("name", "").strip()
    email    = request.form.get("email", "").strip()
    password = request.form.get("password", "").strip()

    if not name or not email or not password:
        return render_template("register.html",
                               error="All fields are required.",
                               name=name, email=email)

    if len(password) < 8:
        return render_template("register.html",
                               error="Password must be at least 8 characters.",
                               name=name, email=email)

    db = get_db()
    existing = db.execute(
        "SELECT id FROM users WHERE email = ?", (email,)
    ).fetchone()

    if existing:
        db.close()
        return render_template("register.html",
                               error="An account with that email already exists.",
                               name=name, email=email)

    try:
        db.execute(
            "INSERT INTO users (name, email, password_hash) VALUES (?, ?, ?)",
            (name, email, generate_password_hash(password)),
        )
        db.commit()
    except sqlite3.IntegrityError:
        return render_template("register.html",
                               error="An account with that email already exists.",
                               name=name, email=email)
    finally:
        db.close()

    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if session.get("user_id"):
        return redirect(url_for("landing"))

    if request.method == "GET":
        return render_template("login.html")

    email    = request.form.get("email", "").strip()
    password = request.form.get("password", "").strip()

    if not email or not password:
        return render_template("login.html", error="Invalid email or password.")

    db   = get_db()
    user = db.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    db.close()

    if not user or not check_password_hash(user["password_hash"], password):
        return render_template("login.html", error="Invalid email or password.")

    session["user_id"]   = user["id"]
    session["user_name"] = user["name"]
    return redirect(url_for("profile"))


# ------------------------------------------------------------------ #
# Placeholder routes — students will implement these                  #
# ------------------------------------------------------------------ #

@app.route("/terms")
def terms():
    return render_template("terms.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/profile")
def profile():
    user_id = session.get("user_id")
    if not user_id:
        return redirect(url_for("login"))

    user = {
        "name": session.get("user_name", "Demo User"),
        "email": "demo@spendly.com",
        "member_since": "January 2026",
    }
    stats = {
        "total_spent": "₹6,300.00",
        "transaction_count": 8,
        "top_category": "Shopping",
    }
    transactions = [
        {"date": "Jun 22", "description": "Dinner with friends",  "category": "Food",          "amount": "₹280.00"},
        {"date": "Jun 18", "description": "Miscellaneous",         "category": "Other",         "amount": "₹450.00"},
        {"date": "Jun 15", "description": "Clothing",              "category": "Shopping",      "amount": "₹2,200.00"},
        {"date": "Jun 12", "description": "Movie tickets",         "category": "Entertainment", "amount": "₹600.00"},
        {"date": "Jun 08", "description": "Pharmacy",              "category": "Health",        "amount": "₹800.00"},
        {"date": "Jun 05", "description": "Electricity bill",      "category": "Bills",         "amount": "₹1,500.00"},
        {"date": "Jun 04", "description": "Uber ride",             "category": "Transport",     "amount": "₹120.00"},
        {"date": "Jun 02", "description": "Lunch at café",         "category": "Food",          "amount": "₹350.00"},
    ]
    categories = [
        {"name": "Shopping",      "amount": "₹2,200", "pct": 35},
        {"name": "Bills",         "amount": "₹1,500", "pct": 24},
        {"name": "Health",        "amount": "₹800",   "pct": 13},
        {"name": "Entertainment", "amount": "₹600",   "pct": 10},
        {"name": "Food",          "amount": "₹630",   "pct": 10},
        {"name": "Other",         "amount": "₹450",   "pct": 7},
        {"name": "Transport",     "amount": "₹120",   "pct": 2},
    ]
    return render_template("profile.html",
                           user=user,
                           stats=stats,
                           transactions=transactions,
                           categories=categories)


@app.route("/expenses/add")
def add_expense():
    return "Add expense — coming in Step 7"


@app.route("/expenses/<int:id>/edit")
def edit_expense(id):
    return "Edit expense — coming in Step 8"


@app.route("/expenses/<int:id>/delete")
def delete_expense(id):
    return "Delete expense — coming in Step 9"


if __name__ == "__main__":
    app.run(debug=True, port=5001)
