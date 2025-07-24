import os
from flask import Flask, request, render_template, flash, redirect, session
from lib.database_connection import get_flask_database_connection , DatabaseConnection
from lib.user_repositiory import UserRepository
from lib.user import User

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
                return redirect("/")
            session['user_id']=user.id
            return redirect("/userpage")

        return render_template("home.html")

    # Left in as would be userpage
    @app.route("/PAGE TO BE DETERMINED")
    def user_page():
        return render_template("PAGE TO BE DETERMINED.html")
    
    # @app.route('/', methods=['POST'])
    # def create_account():
    #     connection = get_flask_database_connection(app)
    #     repository = UserRepository(connection)
    #     username = request.form['username']
    #     if not User.password_suitable(password):
    #         flash("Password must be at least 8 characters long and include a number and a special character.")
    #         return render_template('create_account.html')
    #     phone_number = request.form['phone_number']
    #     if not User.phone_number_suitable(phone_number):
    #         flash("phone number must be 11 numbers and start with 07")
    #         return render_template('create_account.html')
    #     user = User(None, request.form['username'], password, request.form['email'], phone_number)
    #     user = repository.create(user)
    #     return redirect('/')