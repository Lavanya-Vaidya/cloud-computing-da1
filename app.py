from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# A simple in-memory task list for the first deployment.
# Tasks reset when the application restarts
tasks = []
next_id = 1


@app.route("/")
def home():
    return render_template("index.html", tasks=tasks)


@app.route("/add", methods=["POST"])
def add_task():
    global next_id
    title = request.form.get("title", "").strip()

    if title:
        tasks.append({"id": next_id, "title": title, "completed": False})
        next_id += 1

    return redirect(url_for("home"))


@app.route("/complete/<int:task_id>", methods=["POST"])
def complete_task(task_id):
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            break
    return redirect(url_for("home"))


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete_task(task_id):
    global tasks
    tasks = [task for task in tasks if task["id"] != task_id]
    return redirect(url_for("home"))


@app.route("/health")
def health():
    return {"status": "Cloud Task Tracker is running"}, 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
