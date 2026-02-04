from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask (__name__)
CORS(app)

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    conn = sqlite3.connect("main.db")
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)", (email, password))
        conn.commit()
        userID = cursor.lastrowid
        return jsonify({"id": userID, "email": email}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 400
    

@app.route("/categories", methods = ["POSS"])
def create_category():
    data = request.get_json()
    user_id = data.get("userID")
    category_name = data.get("category_name")

    conn = sqlite3.connect("main.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO categories (userID, category_name) VALUES (?, ?)", (user_id, category_name))
    conn.commit()
    categoryId = cursor.lastrowid
    conn.close()

    return jsonify({"id": categoryId, "category_name": category_name}), 201


@app.route("/categories", methods = ["GET"])
def get_category():
    user_id = 