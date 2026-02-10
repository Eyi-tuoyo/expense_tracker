from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3

app = Flask (__name__)
CORS(app)
def get_db():
    conn = sqlite3.connect("main.db")
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/users", methods=["POST"])
def create_user():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO users (email, password) VALUES (?, ?)", (email, password))
        conn.commit()
        userID = cursor.lastrowid
        return jsonify({"id": userID, "email": email}), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Email already exists"}), 400
    

@app.route("/categories", methods = ["POST"])
def create_category():
    data = request.get_json()
    user_id = data.get("userID")
    category_name = data.get("category_name")

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO categories (userID, category_name) VALUES (?, ?)", (user_id, category_name))
    conn.commit()
    categoryId = cursor.lastrowid
    conn.close()

    return jsonify({"id": categoryId, "category_name": category_name}), 201


@app.route("/get_categories", methods = ["GET"])
def get_category():
    user_id = request.args.get("userID")

    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT categoriesID, category_name FROM categories WHERE userID = ?",(user_id,))

    rows = cursor.fetchall()
    conn.close()
    return jsonify([{"id": r[0], "name": r[1]} for r in rows ])


@app.route("/login", methods = ["POST"])
def login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    if not email or not password :
        return jsonify ({"msg": "Missing email or Password"}), 400
    conn = get_db()
    user = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
    conn.close()
    if user and user ["password"] == password:
        return jsonify({"msg": "Logged in"}), 200
    else:
        return jsonify({"msg": "Invaild Credentials"}), 401
    


    
@app.route("/expenses", methods = ["POST"])
def create_expenses():
    data = request.get_json()

    user_id = data.get("userID")
    category_id = data.get("categoriesID")
    amount = data.get("Amount")
    note = data.get("note")

    if not user_id or not category_id or not amount:
        return jsonify({"error": "Missing required field"}), 400
    
    try:
        amount = float(amount)
    except:
        return jsonify({"error": "Amount must be a number"}), 400
    
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO Expenses (userID, categoriesID, Amount, note) VALUES (?, ?, ?, ?)", (user_id, category_id, amount, note))

    conn.commit()
    expense_id = cursor.lastrowid
    conn.close()
    return jsonify({"id": expense_id}), 201


@app.route("/expenses/<int:expense_id>", methods = ["DELETE"])
def delete_expense(expense_id):

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Expenses WHERE ExpensesID = ?", (expense_id))
    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Expense not found"}), 400
    conn.close()
    return jsonify({"msg": "Expense deleted"}), 200


@app.route("/expenses", methods=["GET"])
def get_expenses():
    user_id = request.args.get("userID")

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ExpensesID, Amount, note
        FROM Expenses
        WHERE userID = ?
    """, (user_id,))

    rows = cursor.fetchall()
    conn.close()

    return jsonify([
        {"id": r[0], "amount": r[1], "note": r[2]}
        for r in rows
    ])



if __name__ == "__main__":
    app.run()
