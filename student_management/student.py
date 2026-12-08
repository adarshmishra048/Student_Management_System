class Student:

    def __init__(self, student_id, name, age, city):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.city = city
        self.marks = {}

    def display_details(self):
        print("\n----- STUDENT DETAILS -----")
        print(f"Student ID: {self.student_id}")
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")
        print(f"City: {self.city}")
        print(f"Marks: {self.marks}")

    def calculate_average(self):

        if not self.marks:
            return 0

        total_marks = sum(self.marks.values())
        average = total_marks / len(self.marks)

        return average

    def calculate_grade(self):

        if not self.marks:
            return "N/A"

        average = self.calculate_average()

        if average >= 90:
            return "A+"
        elif average >= 80:
            return "A"
        elif average >= 70:
            return "B"
        elif average >= 60:
            return "C"
        elif average >= 50:
            return "D"
        else:
            return "F"
