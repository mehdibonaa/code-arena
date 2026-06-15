from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# read_users()
# write_users()
def read_users():

    with open(
        "data/users.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def write_users(data):

    with open(
        "data/users.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )
@app.route('/')
def home():
    return "Hello World"


@app.route("/login", methods=["POST"])
def login():

    data = read_users()

    body = request.get_json()

    email = body.get("email")
    password = body.get("password")

    for user in data["users"]:

        if (
            user["email"] == email
            and
            user["password"] == password
        ):

            return jsonify({
                "message": "Login successful",
                "user": {
                    "id": user["id"],
                    "username": user["username"],
                    "level": user["level"],
                    "xp": user["xp"]
                }
            })

    return jsonify({
        "error": "Invalid email or password"
    }), 401


@app.route("/forgot-password", methods=["PUT"])
def forgot_password():

    data = read_users()

    body = request.get_json()

    email = body.get("email")
    new_password = body.get("new_password")

    for user in data["users"]:

        if user["email"] == email:

            user["password"] = new_password

            write_users(data)

            return jsonify({
                "message": "Password updated successfully"
            })

    return jsonify({
        "error": "User not found"
    }), 404

@app.route("/questions", methods=["GET"])
def get_questions():

    data = read_questions()

    return jsonify(data["questions"])

@app.route("/submit-quiz", methods=["POST"])
def submit_quiz():

    questions_data = read_questions()

    body = request.get_json()

    answers = body.get("answers", [])

    score = 0

    for i, question in enumerate(
        questions_data["questions"]
    ):

        if (
            i < len(answers)
            and
            answers[i] == question["correct"]
        ):

            score += 1

    return jsonify({
        "score": score,
        "total": len(
            questions_data["questions"]
        )
    })
def read_questions():

    with open(
        "data/questions.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)
    
def read_leaderboard():

    with open(
        "data/leaderboard.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)

@app.route("/leaderboard", methods=["GET"])
def leaderboard():

    data = read_leaderboard()

    return jsonify(
        data["players"]
    )
def read_tasks():

    with open(
        "data/tasks.json",
        "r",
        encoding="utf-8"
    ) as f:

        return json.load(f)


def write_tasks(data):

    with open(
        "data/tasks.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            data,
            f,
            indent=4,
            ensure_ascii=False
        )

@app.route("/tasks", methods=["GET"])
def get_tasks():

    data = read_tasks()

    return jsonify(
        data["tasks"]
    )
    
@app.route("/tasks", methods=["POST"])
def add_task():

    data = read_tasks()

    body = request.get_json()

    new_task = {
        "id": len(data["tasks"]) + 1,
        "title": body["title"],
        "description": body["description"],
        "status": "To Do"
    }

    data["tasks"].append(new_task)

    write_tasks(data)

    return jsonify(new_task), 201 

@app.route("/tasks/<int:id>", methods=["PUT"])
def update_task(id):

    data = read_tasks()

    body = request.get_json()

    for task in data["tasks"]:

        if task["id"] == id:

            task["status"] = body["status"]

            write_tasks(data)

            return jsonify(task)

    return jsonify({
        "error": "Task not found"
    }), 404

@app.route("/tasks/<int:id>", methods=["DELETE"])
def delete_task(id):

    data = read_tasks()

    data["tasks"] = [
        task
        for task in data["tasks"]
        if task["id"] != id
    ]

    write_tasks(data)

    return jsonify({
        "message": "Task deleted"
    })

@app.route("/profile/<int:id>", methods=["GET"])
def profile(id):

    data = read_users()

    for user in data["users"]:

        if user["id"] == id:

            return jsonify(user)

    return jsonify({
        "error": "User not found"
    }), 404

@app.route("/dashboard", methods=["GET"])
def dashboard():

    return jsonify({
        "totalQuiz": 24,
        "avgScore": 85,
        "bestScore": 100,
        "level": 12
    })

if __name__ == '__main__':
    app.run(debug=True) 