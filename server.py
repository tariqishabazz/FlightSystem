from flask import Flask, request, jsonify
from backend import FlightManager
from flask_cors import CORS # CORS is used to handle Cross-Origin Resource Sharing, which allows the frontend and backend to communicate even if they are hosted on different domains or ports, for example, localhost:3000 and localhost:5000

app = Flask(__name__) # this is the main Flask application instance, a flask application instance is an object that represents the web application and handles routing, requests, and responses
CORS(app)

flights_database = FlightManager("flights.json")

@app.route('/flights', methods=['GET']) # this is something called a route decorator, it tells Flask that the function below it should be called when a GET request is made to the '/flights' URL

# this method will be called when a GET request is made to the '/flights' URL, a get request is used to retrieve data from a server
# in this case, we are retrieving all flight data stored in the flights_database instance
def get_all_flights():
    all_current_flights = flights_database.get_flights()
    return jsonify(all_current_flights)

if __name__ == "__main__":
    app.run(debug=True)