from student import Student
from storage import students, save_students


#! Register Student
def register_student():

    print("\n----- REGISTER NEW STUDENT -----")

    student_id = input("Enter Student ID: ").strip()

    if student_id in students:
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ").strip()

    try:
        age = int(input("Enter Student Age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

    except ValueError:
        print("Invalid age! Please enter a valid number.")
        return

    if age <= 0:
        print("Age must be greater than zero!")
        return

    city = input("Enter Student City: ").strip()

    student = Student(student_id, name, age, city)

    students[student_id] = student

    save_students()

    print("\nStudent registered successfully!")
    student.display_details()


#! Display all students
def display_all_students():

    print("\n----- ALL REGISTERED STUDENTS -----")

    if not students:
        print("No students registered yet!")
        return

    for student_id, student in students.items():
        student.display_details()


# ! Search student
def search_student():

    print("\n----- SEARCH STUDENT -----")

    student_id = input("Enter Student ID to Search: ").strip()

    if student_id in students:
        print("\nStudent Found")
        students[student_id].display_details()
    else:
        print("\nStudent Not Found")


# ! Add or update marks
def add_or_update_marks():

    print("\n----- ADD OR UPDATE MARKS -----")

    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty!")
        return

    if student_id not in students:
        print("Student not found!")
        return

    student = students[student_id]

    subject = input("Enter subject name: ").strip()

    if not subject:
        print("Subject name cannot be empty!")
        return

    try:
        marks = float(input("Enter marks (0-100): "))

        if marks < 0 or marks > 100:
            print("Marks must be between 0 and 100!")
            return

    except ValueError:
        print("Invalid marks! Please enter number.")
        return

    if marks < 0 or marks > 100:
        print("Marks must be between 0 and 100!")
        return

    student.marks[subject] = marks

    save_students()

    print("\nMarks saved successfully!")
    student.display_details()


# ! Calculate grade
def calculate_grade():

    print("\n----- CALCULATE STUDENT GRADE -----")

    student_id = input("Enter student ID: ").strip()

    if student_id not in students:
        print("Student not found!")
        return

    student = students[student_id]

    if not student.marks:
        print("No marks are available for this student!")
        return

    average = student.calculate_average()
    grade = student.calculate_grade()

    print(f"\nStudent Name: {student.name}")
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")


# ! Delete student
def delete_student():

    print("\n----- DELETE STUDENT -----")

    student_id = input("Enter Student ID to delete: ").strip()

    if student_id not in students:
        print("Student not found!")
        return

    student = students[student_id]

    print("\nStudent Details:")
    student.display_details()

    confirmation = input("Are you sure you want to delete this student? (yes/no): ")

    if confirmation.lower().strip() in ("yes", "y"):
        del students[student_id]
        save_students()
        print("Student deleted successfully!")
    else:
        print("Deletion cancelled!")


# ! Generate student report
def generate_student_report():

    print("\n----- GENERATE STUDENT REPORT -----")

    student_id = input("Enter Student ID: ").strip()

    if student_id not in students:
        print("Student not found!")
        return

    student = students[student_id]

    print("\n========== STUDENT REPORT ==========")
    print(f"Student ID: {student.student_id}")
    print(f"Name: {student.name}")
    print(f"Age: {student.age}")
    print(f"City: {student.city}")

    print("\n----- SUBJECT-WISE MARKS -----")

    if not student.marks:
        print("No marks available.")
        print("Average Marks: Not available")
        print("Grade: Not available")
        return

    for subject, marks in student.marks.items():
        print(f"{subject}: {marks}")

    average = student.calculate_average()
    grade = student.calculate_grade()

    print("\n----- ACADEMIC PERFORMANCE -----")
    print(f"Average Marks: {average:.2f}")
    print(f"Grade: {grade}")
    print("===================================")
