from flask import Flask, render_template, request, redirect, url_for
from db import list_rounds, list_courses, save_round

app = Flask(__name__)


@app.route("/")
def home():
    rounds = list_rounds(1)
    return render_template("rounds.html", rounds=rounds)


@app.route("/new", methods=["GET", "POST"])
def new_round():
    courses = list_courses()
    errors = []

    if request.method == "POST":
        course_id = int(request.form["course_id"])
        played_on = request.form["played_on"]

        strokes = []
        for hole in range(1, 10):
            value = request.form.get(f"hole{hole}", "")
            strokes.append(int(value) if value.isdigit() else None)

        if not played_on:
            errors.append("Please choose a date")

        if not errors:
            errors = save_round(1, course_id, played_on, strokes)

        if not errors:
            return redirect(url_for("home"))

    return render_template("new_round.html", courses=courses, errors=errors)


if __name__ == "__main__":
    app.run(debug=True, port=5001)