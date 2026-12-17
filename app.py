from flask import Flask, jsonify

app = Flask(__name__)

# Student information
students = [
    {"id": 1, "name": "Ravi", "branch": "CSE"},
    {"id": 2, "name": "Sita", "branch": "ECE"},
    {"id": 3, "name": "Kiran", "branch": "IT"}
]

# Home route
@app.route('/', methods=['GET'])
def home():
    return "Welcome to Student Web Service"

# Get all students
@app.route('/student', methods=['GET'])
def get_students():
    return jsonify(students)

# Run the Flask server
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)