from flask import Flask, jsonify, request
from flask_cors import CORS

import db

app = Flask(__name__)
CORS(app)

# Instructions:
# - Use the functions in backend/db.py in your implementation.
# - You are free to use additional data structures in your solution
# - You must define and tell your tutor one edge case you have devised and how you have addressed this

def _error(message="Not found"):
    return jsonify({"error": message}), 404
    


@app.route("/students")
def get_students():
    """
    Route to fetch all students from the database
    return: Array of student objects
    """
    # TODO: replace with your implementation. This is a mock response
    # return jsonify([
    #     {'course': 'COMP1531', 'id': 1, 'mark': 85, 'name': 'Alice Zhang'},
    #     {'course': 'COMP1531', 'id': 2, 'mark': 72, 'name': 'Bob Smith'}
    # ]), 200

    try:
        return jsonify(db.get_all_students()), 200
    except Exception as e:
        return _error(str(e))



@app.route("/students", methods=["POST"])
def create_student():
    """
    Route to create a new student
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The created student if successful
    """

    # Getting the request body - replace with your implementation
    student_data = request.json

    try:
        student_data = request.json

        name = student_data.get("name")
        course = student_data.get("course")
        mark_str = student_data.get("mark") 

        if not isinstance(name, str) or not name.strip():
            return _error("Name is required")
        if not isinstance(course, str) or not course.strip():
            return _error("Course is required")
        
        #edge case: missing mark defaults to zero
        if mark_str is None:
            mark = 0
        else:
            if isinstance(mark_str, bool):
                raise ValueError("Mark must be an integer")
            try:
                mark = int(mark_str)
            except Exception as e:
                raise ValueError("Mark must be an integer") from e
            if mark < 0 or mark > 100:
                raise ValueError("Mark must be in range(0 - 100)")

        new_student = db.insert_student(name.strip(), course.strip(), mark)
        return jsonify(new_student), 200

    except Exception as e:
        return _error(str(e))


@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):
    """
    Route to update student details by id
    param name: The name of the student (from request body)
    param course: The course the student is enrolled in (from request body)
    param mark: The mark the student received (from request body)
    return: The updated student if successful
    """
    try:
        student_data = request.json

        name = student_data.get("name")
        course = student_data.get("course")
        mark_str = student_data.get("mark") 

        if not isinstance(name, str) or not name.strip():
            return _error("Name must be string")
        if not isinstance(course, str) or not course.strip():
            return _error("Course must be string")
        

        #edge case: missing mark defaults to zero
        if mark_str is None:
            mark = None
        else:
            if isinstance(mark_str, bool):
                raise ValueError("Mark must be an integer")
            try:
                mark = int(mark_str)
            except Exception as e:
                raise ValueError("Mark must be an integer") from e
            if mark < 0 or mark > 100:
                raise ValueError("Mark must be in range(0 - 100)")

        updated_student = db.update_student(student_id, name.strip(), course.strip(), mark)
        if updated_student is None:
            return _error("Student not found")
        return jsonify(updated_student), 200

    except Exception as e:
        return _error(str(e))

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):
    """
    Route to delete student by id
    return: The deleted student
    """
    try:
        delete_student = db.delete_student(student_id)
        if delete_student is None:
            return _error("Student not found")
        return jsonify(delete_student), 200
    except Exception as e:
        return _error(str(e))


@app.route("/stats")
def get_stats():
    """
    Route to show the stats of all student marks 
    return: An object with the stats (count, average, min, max)
    """
    try:
        students = db.get_all_students()

        marks = [s.get("mark") for s in students if s.get("mark") is not None]

        count = len(marks)

        if count == 0:
            return jsonify({"count": 0, "average": 0, "min": None, "max": None})
        average = sum(marks) / count

        return jsonify({"count": count, "average": average, "min": min(marks), "max": max(marks)}), 200


    except Exception as e:
        return _error(str(e))


@app.route("/")
def health():
    """Health check."""
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
