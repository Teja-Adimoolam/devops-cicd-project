
from flask import Flask, request, jsonify

app = Flask(__name__)

employees = []

@app.route("/")
def home():
    return jsonify({
        "message": "Employee Management System is running!",
        "status": "success"
    })

@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees)

@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json()

    if not data or not data.get("name") or not data.get("role"):
        return jsonify({"error": "Name and role are required"}), 400

    employee = {
        "id": len(employees) + 1,
        "name": data["name"],
        "role": data["role"]
    }

    employees.append(employee)

    return jsonify(employee), 201

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
