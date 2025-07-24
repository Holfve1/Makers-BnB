import os
from flask import Flask, request, render_template, flash, redirect
from lib.database_connection import get_flask_database_connection
from lib.space import Space 

def apply_userpage_routes(app):

    @app.route('/userpage', methods=['GET'])
    def userpage_display():
        return render_template('userpage.html')
    
    @app.route("/find_space", methods=["POST"])
    def find_space():
        return render_template("find_space.html")
    
    # @app.route("/userpage/save_data", methods=['POST'])
    # def userpage_save_data():
    #     #connection = get_flask_database_connection(app)
    #     #repository = SpaceRepository(connection)
    #     title = request.form.get('title')
    #     description = request.form.get('description')
    #     price_str = request.form.get('price')

    #             # --- Data Validation ---
    #     if not Space.title_suitable(title):
    #         flash("Title must be between 3 and 100 characters long.", "error")
    #         return render_template('userpage.html', title=title, description=description, price=price_str)

    #     price = float(price_str)
    #     current_user_id = 1 

