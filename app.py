import os
from flask import Flask, request, render_template, redirect, url_for
from lib.database_connection import get_flask_database_connection

# Create a new Flask app
app = Flask(__name__)

# == Your Routes Here ==

# GET /index
# Returns the homepage
# Try it:
#   ; open http://localhost:5001/index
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


# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
