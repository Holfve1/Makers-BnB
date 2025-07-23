import os
from flask import Flask, request, render_template, flash, redirect
from lib.database_connection import get_flask_database_connection
from lib.space import Space


def apply_find_space_routes(app):

    @app.route('/find_space', methods=['GET'])
    def find_space_form():
        return render_template('find_space.html')
    
    # @app.route('/search_spaces', methods=['POST'])
    # def search_spaces_results():
    #     connection = get_flask_database_connection(app)
        #repository = SpaceRepository(connection)
        #search_query = request.form.get('search_query', '').strip() # Get search query from form


# --- SIMULATE SPACE REPOSITORY DATA ---
#all_mock_spaces = [
#Space(id=1, name="Cozy City Apartment", description="A charming apartment in the heart of the city, perfect for solo travelers.", price_per_night=120.00, user_id=1),
#Space(id=2, name="Spacious Family Home", description="Perfect for a large family, with a big garden and outdoor play area.", price_per_night=350.50, user_id=2)
#]

#found_spaces = [] # Initialize empty list for results
