import json
from student import Student

students = {}


def save_students():

    with open("students.json", "w") as file:

        student_data = {}

        for student_id, student in students.items():

            student_data[student_id] = {
                "name": student.name,
                "age": student.age,
                "city": student.city,
                "marks": student.marks,
            }

        json.dump(student_data, file, indent=4)

    print("Student records saved successfully!")


def load_students():

    global students, loading_successful

    students.clear()
    loading_successful = False

    try:
        with open("students.json", "r") as file:
            student_data = json.load(file)

        if not isinstance(student_data, dict):
            print("Invalid student data format!")
            return

        loading_successful = True

        for student_id, data in student_data.items():

            student = Student(student_id, data["name"], data["age"], data["city"])

            student.marks = data["marks"]

            students[student_id] = student

        print("Student records loaded successfully!")

    except FileNotFoundError:
        students.clear()
        loading_successful = True
        print("No saved records found. Starting with an empty system.")

    except json.JSONDecodeError:
        print("Saved records file is invalid or corrupted!")
