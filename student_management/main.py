import storage

from operations import (
    register_student,
    display_all_students,
    search_student,
    add_or_update_marks,
    calculate_grade,
    delete_student,
    generate_student_report
)


def main():

    storage.load_students()

    while True:

        print("\n----- STUDENT MANAGEMENT SYSTEM -----")
        print("1. Register Student")
        print("2. Display All Students")
        print("3. Search Student")
        print("4. Add or Update Marks")
        print("5. Calculate Grade")
        print("6. Delete Student")
        print("7. Generate Student Report")
        print("0. Save & Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            register_student()

        elif choice == "2":
            display_all_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            add_or_update_marks()

        elif choice == "5":
            calculate_grade()

        elif choice == "6":
            delete_student()

        elif choice == "7":
            generate_student_report()

        elif choice == "0":

            if storage.loading_successful:
                storage.save_students()
            else:
                print("Saving cancelled because student records could not be loaded safely!")

            print("Thank you for using the system!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()

