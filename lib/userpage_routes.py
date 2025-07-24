import os
from flask import Flask, request, render_template, flash, redirect, session
from lib.database_connection import get_flask_database_connection
from lib.space import Space 
from lib.user_repositiory import UserRepository
from lib.space_repository import SpaceRepository

def apply_userpage_routes(app):

    @app.route('/userpage', methods=['GET'])
    def userpage_display():

        connection = get_flask_database_connection(app)
        user_repo = UserRepository(connection)
        space_repo = SpaceRepository(connection)

        user_id = session.get('user_id')
        if not user_id:
            flash("Please log in.")
            return redirect('/')


        user = user_repo.find(user_id)
        user_spaces = space_repo.find_by_user_id(user_id)

        print("User ID from session:", user_id)
        print("User:", user.username)
        print("Spaces:", user_spaces)

        return render_template(
            'userpage.html',
            username=user.username,
            email=user.email,
            phone_number=user.phone_number,
            spaces=user_spaces
        )
    
    @app.route("/find_space", methods=["POST"])
    def find_space():
        return render_template("find_space.html")

