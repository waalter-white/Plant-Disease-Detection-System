
from flask import Flask

# Create our Flask application
app = Flask(__name__)

# First test route
@app.route("/")
def home():
    return "Plant Disease Detection Backend is Running!"

# Start the server
if __name__ == "__main__":
    app.run(debug=True)