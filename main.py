import json
from pathlib import Path

DATA_FILE = Path("students.json")


def load_students():
    """Load student records from the JSON file."""
    if not DATA_FILE.exists():
        return []
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Could not read students.json. Starting with an empty list.")
        return []


def save_students(students):
    """Save student records to the JSON file."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)


def calculate_grade(marks):
    if marks >= 90:
        return "A+"
    if marks >= 80:
        return "A"
    if marks >= 70:
        return "B"
    if marks >= 60:
        return "C"
    if marks >= 40:
        return "D"
    return "F"


def add_student(students):
    roll_no = input("Enter roll number: ").strip()

    if any(student["roll_no"] == roll_no for student in students):
        print("A student with that roll number already exists.")
        return

    name = input("Enter student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    try:
        marks = float(input("Enter marks (0-100): "))
        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Please enter marks as a number.")
        return

    students.append({
        "roll_no": roll_no,
        "name": name,
        "marks": marks
    })
    save_students(students)
    print("Student added successfully!")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\n{:<12} {:<25} {:<10} {:<8}".format(
        "Roll No.", "Name", "Marks", "Grade"
    ))
    print("-" * 58)

    for student in students:
        marks = student["marks"]
        print("{:<12} {:<25} {:<10} {:<8}".format(
            student["roll_no"],
            student["name"][:24],
            marks,
            calculate_grade(marks)
        ))


def search_student(students):
    roll_no = input("Enter roll number to search: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            print("\nStudent found:")
            print(f"Name:  {student['name']}")
            print(f"Roll:  {student['roll_no']}")
            print(f"Marks: {student['marks']}")
            print(f"Grade: {calculate_grade(student['marks'])}")
            return

    print("No student found with that roll number.")


def delete_student(students):
    roll_no = input("Enter roll number to delete: ").strip()

    for student in students:
        if student["roll_no"] == roll_no:
            students.remove(student)
            save_students(students)
            print("Student deleted successfully.")
            return

    print("No student found with that roll number.")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add student")
        print("2. View all students")
        print("3. Search student")
        print("4. Delete student")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            delete_student(students)
        elif choice == "5":
            print("Thank you for using the Student Management System!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 5.")


if __name__ == "__main__":
    main()
