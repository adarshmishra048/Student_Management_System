# 🎓 Student Management System

A command-line Student Management System developed using Python. This project demonstrates practical Python programming concepts, Object-Oriented Programming (OOP), modular architecture, exception handling, input validation, and JSON-based data persistence.

## 🚀 Features

- **Register Students:** Add new students with their ID, name, age, and city.
- **Display Students:** View all registered student records.
- **Search Students:** Find students using their unique student ID.
- **Manage Marks:** Add or update marks for individual subjects.
- **Calculate Grades:** Calculate average marks and automatically assign grades.
- **Delete Students:** Remove student records with confirmation.
- **Generate Reports:** Generate detailed reports for individual students.
- **JSON Persistence:** Save and load student records using JSON.
- **Input Validation:** Validate student information and marks.
- **Error Handling:** Handle invalid inputs, missing files, and corrupted JSON data.

## 🛠️ Technologies Used

- Python 3
- Object-Oriented Programming (OOP)
- JSON
- Exception Handling
- File Handling
- Modular Programming
- Git and GitHub

## 📁 Project Structure

```text
Student_Management_System/
│
├── .gitignore
├── README.md
│
└── student_management/
    ├── main.py
    ├── student.py
    ├── operations.py
    └── storage.py
```

### Module Responsibilities

| File | Responsibility |
|---|---|
| `main.py` | Application entry point and menu-driven interface |
| `student.py` | Student class and student-related methods |
| `operations.py` | Registration, searching, updating marks, deleting and reporting |
| `storage.py` | Loading and saving student records using JSON |

**Note:** The `students.json` file is generated automatically when the application saves student records. It is excluded from GitHub to avoid publishing student data.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/adarshmishra048/Student_Management_System.git
```

### 2. Navigate to the Application Directory

```bash
cd Student_Management_System/student_management
```

### 3. Create a Virtual Environment (Recommended)

```bash
python3 -m venv .venv
```

### 4. Activate the Virtual Environment

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Run the Application

```bash
python main.py
```

No external Python packages are currently required. The application uses Python's standard library.

## 💻 Application Menu

The application provides the following options:

```text
----- STUDENT MANAGEMENT SYSTEM -----

1. Register Student
2. Display All Students
3. Search Student
4. Add or Update Marks
5. Calculate Grade
6. Delete Student
7. Generate Student Report
0. Save & Exit
```

## 📚 Python Concepts Practised

This project helped me apply the following Python concepts:

- Variables and data types
- Conditional statements and loops
- Functions and modular programming
- Dictionaries and collections
- Object-Oriented Programming
- Classes and objects
- Encapsulation and inheritance
- Exception handling
- File handling
- JSON serialization and deserialization
- Input validation
- Code reusability and DRY principles

## 🎯 Project Objective

The main objective of this project was to strengthen my Python programming skills by developing a practical application that combines multiple Python concepts into a structured, maintainable program.

## 👨‍💻 Author

**Adarsh**

GitHub: [@adarshmishra048](https://github.com/adarshmishra048)

---

⭐ If you find this project useful, feel free to explore the repository!