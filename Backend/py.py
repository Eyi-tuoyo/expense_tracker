@app.route("/expenses/<int:expense_id>", methods = ["DELETE"])
def delete_expense(expense_id):
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM Expenses Where ExpensesID = ?", (expense_id,))
    conn.commit

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Expense not found"}), 404
    
    conn.close()
    return jsonify({"msg": "Expense deleted"})