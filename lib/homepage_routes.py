import os
from flask import Flask, request, render_template, flash, redirect
from lib.database_connection import get_flask_database_connection , DatabaseConnection
from lib.user_repositiory import UserRepository


def apply_homepage_routes(app):
    connection = get_flask_database_connection(app)
    user_repo = UserRepository(connection)
    
    @app.route("/", methods=["GET", "POST"])
    def login():
        if request.method == "POST":
            username = request.form["username"]
            password = request.form["password"]

            user = user_repo.find_by_username(username)

            if not user or user.password != password:
                flash("Incorrect username or password")
                return render_template("home.html")

            return redirect("/userpage")

        return render_template("home.html")

    # Left in as would be userpage
    @app.route("/PAGE TO BE DETERMINED")
    def user_page():
        return render_template("PAGE TO BE DETERMINED.html")