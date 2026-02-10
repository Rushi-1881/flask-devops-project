from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory database (Simple list for now)
tasks = [
    {"id": 1, "title": "Complete DevOps Project", "done": False},
    {"id": 2, "title": "Apply for Internships", "done": False}
]

@app.route('/')
def home():
    return jsonify({"message": "Welcome to the Task Manager API", "status": "Running"})

@app.route('/tasks', methods=['GET'])
def get_tasks():
    return jsonify({"tasks": tasks})

@app.route('/tasks', methods=['POST'])
def add_task():
    new_task = request.get_json()
    tasks.append(new_task)
    return jsonify({"message": "Task added successfully!", "task": new_task}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)