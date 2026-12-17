from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = [
    {
         "id": 1,
         "title": "Выучить Flask"
     },
     {
         "id": 2,
         "title": "Сделать API"
     }
]

@app.route("/")
def home():
    return "Hi world"

@app.route("/about")
def about():
    return "менің ең бірінші сайтым"

@app.route("/api/tasks")
def get_tasks():
    return jsonify(tasks)

@app.route("/api/tasks/", methods=["POST"])
def create_task():
    data = request.json

    new_task = {
        "id": len(tasks) + 1,
        "title": data["title"]
    }

    tasks.append(new_task)

    return jsonify(new_task), 201




if __name__ == "__main__":
   app.run(host="0.0.0.0", port=8000, debug=True)