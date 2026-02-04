from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask (__name__)
CORS(app)

@app.route("/home", methods =["POST"])
def user():
    data = request.get_json()
    
