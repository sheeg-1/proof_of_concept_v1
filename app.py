
import sqlite3
from flask import Flask, render_template, request, redirect, session
from database import save_response
from grading import grading
from test_llm import generate_maturity_explanation

app = Flask(__name__)


# Required for Flask sessions
app.secret_key = "my_secret_key"


@app.route("/")
def q1():
    return render_template("q1.html")


@app.route("/q2", methods=["POST"])
def q2():
    session["answer1"] = request.form.get("rating")
    return render_template("q2.html")


@app.route("/q3", methods=["POST"])
def q3():
    session["answer2"] = request.form.get("rating")
    return render_template("q3.html")


@app.route("/complete", methods=["POST"])
def complete():
    session["answer3"] = request.form.get("rating")
    final_grade = grading()
    save_response(session["answer1"], session["answer2"], session["answer3"], final_grade)
    explanation = generate_maturity_explanation (final_grade)
    return render_template(
    "results.html",
    final_grade=final_grade,
    explanation=explanation
)





if __name__ == "__main__":
    app.run(debug=True)


