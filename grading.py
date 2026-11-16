from flask import session
import math

def grading():
    # Retrieve all three answers
    answer1 = session.get("answer1")
    answer2 = session.get("answer2")
    answer3 = session.get("answer3")

    # Calculate the total score
    overall_grade = math.floor((int(answer1) + int(answer2) + int(answer3)) / 3)

    return overall_grade

