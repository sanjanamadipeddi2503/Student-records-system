import csv
import json
from pathlib import Path

# Change this to "students.json" to use JSON instead of CSV.
DATA_FILE = Path("students.csv")
FIELDS = ["student_id", "name", "age", "grade"]


def load_students():
    """Read existing records, or return an empty list if the file is new."""
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            if DATA_FILE.suffix.lower() == ".json":
                return json.load(file)

            return list(csv.DictReader(file))

    except (OSError, json.JSONDecodeError, csv.Error) as error:
        print(f"Could not read the data file: {error}")
        return []


def save_students(students):
    """Save all records in CSV or JSON format."""
    try:
        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            if DATA_FILE.suffix.lower() == ".json":
                json.dump(students, file, indent=2)
            else:
                writer = csv.DictWriter(file, fieldnames=FIELDS)
                writer.writeheader()
                writer.writerows(students)
        return True

    except (OSError, csv.Error, TypeError) as error:
        print(f"Could not save the data file: {error}")
        return False


def add_student():
    students = load_students()
    student_id = input("Student ID: ").strip()

    if not student_id:
        print("ID cannot be empty.")
        return

    if any(student["student_id"] == student_id for student in students):
        print("That ID already exists.")
        return

    name = input("Name: ").strip()
    age_text = input("Age: ").strip()
    grade = input("Grade: ").strip()

    try:
        age = int(age_text)
        if age < 1:
            raise ValueError("Age must be positive.")
    except ValueError:
        print("Please enter a valid positive whole number for age.")
        return

    students.append({
        "student_id": student_id,
        "name": name,
        "age": age,
        "grade": grade
    })

    if save_students(students):
        print("Student added.")


def view_students():
    students = load_students()

    if not students:
        print("No student records yet.")
        return

    for student in students:
        print(
            f'ID: {student["student_id"]} | '
            f'Name: {student["name"]} | '
            f'Age: {student["age"]} | '
            f'Grade: {student["grade"]}'
        )


def find_student(students, student_id):
    """Return the matching record, or None if it isn't found."""
    for student in students:
        if student["student_id"] == student_id:
            return student
    return None


def update_student():
    students = load_students()
    student_id = input("ID to update: ").strip()
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    new_name = input(f'New name [{student["name"]}]: ').strip()
    new_age = input(f'New age [{student["age"]}]: ').strip()
    new_grade = input(f'New grade [{student["grade"]}]: ').strip()

    if new_name:
        student["name"] = new_name
    if new_grade:
        student["grade"] = new_grade

    if new_age:
        try:
            age = int(new_age)
            if age < 1:
                raise ValueError
            student["age"] = age
        except ValueError:
            print("Age must be a positive whole number. Update cancelled.")
            return

    if save_students(students):
        print("Student updated.")


def delete_student():
    students = load_students()
    student_id = input("ID to delete: ").strip()
    student = find_student(students, student_id)

    if student is None:
        print("Student not found.")
        return

    students.remove(student)
    if save_students(students):
        print("Student deleted.")


def main():
    actions = {
        "1": add_student,
        "2": view_students,
        "3": update_student,
        "4": delete_student,
    }

    try:
        while True:
            print("\nSTUDENT RECORD SYSTEM")
            print("1. Add student")
            print("2. View all students")
            print("3. Update student")
            print("4. Delete student")
            print("5. Exit")

            choice = input("Choose 1-5: ").strip()

            if choice == "5":
                break

            action = actions.get(choice)
            if action is None:
                print("Choose a number from 1 to 5.")
            else:
                action()

    except (KeyboardInterrupt, EOFError):
        print("\nProgram interrupted.")
    finally:
        print("Program closed.")


if __name__ == "__main__":
    main()