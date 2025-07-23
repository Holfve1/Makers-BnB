import os
from flask import Flask, request, render_template, flash, redirect
from lib.database_connection import get_flask_database_connection

# == Your Routes Here ==

# GET /index
# Returns the homepage
# Try it:
#   ; open http://localhost:5001/index
def apply_homepage_routes(app):

    @app.route('/index', methods=['GET'])
    def get_index():
        return render_template('index.html')

    @app.route("/", methods=["GET", "POST"])
    def home():
        if request.method == "POST":
            username = request.form["username"]
            password = request.form["password"]

            # You can add user verification logic here later

            # Redirect to the user page
            return redirect(url_for("PAGE TO BE DETERMINED"))

        # On GET request, show the login page
        return render_template("home.html")

    # Left in as would be userpage
    @app.route("/PAGE TO BE DETERMINED")
    def user_page():
        return render_template("PAGE TO BE DETERMINED.html")