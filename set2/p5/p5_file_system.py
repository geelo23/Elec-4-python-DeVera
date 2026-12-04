# Full Name: De Vera, John Angelo
# Section: IV-BSIT C
# Activity: P5

import csv
from pathlib import Path


STUDENTS_FILE = Path(__file__).with_name("students.txt")


def load_students():
    students = []
    try:
        with open(STUDENTS_FILE, "r", newline="", encoding="utf-8") as file:
            for line_number, row in enumerate(csv.reader(file), start=1):
                if len(row) != 4:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue
                student_id, name, course_section, average_text = row
                try:
                    average = float(average_text)
                except ValueError:
                    print(f"Skipping invalid average on line {line_number}.")
                    continue
                if not 0 <= average <= 100:
                    print(f"Skipping out-of-range average on line {line_number}.")
                    continue
                if any(student["id"] == student_id for student in students):
                    print(f"Skipping duplicate student ID on line {line_number}.")
                    continue
                students.append(
                    {
                        "id": student_id,
                        "name": name,
                        "course_section": course_section,
                        "average": average,
                    }
                )
    except FileNotFoundError:
        pass
    return students


def save_students(students):
    with open(STUDENTS_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        for student in students:
            writer.writerow(
                [
                    student["id"],
                    student["name"],
                    student["course_section"],
                    f'{student["average"]:.2f}',
                ]
            )


def read_average(prompt, current=None):
    value = input(prompt).strip()
    if not value and current is not None:
        return current
    try:
        average = float(value)
    except ValueError:
        print("Invalid average. Enter a number from 0 to 100.")
        return None
    if not 0 <= average <= 100:
        print("Average must be from 0 to 100.")
        return None
    return average


def display_students(students):
    if not students:
        print("No student records found.")
        return
    print("\n--- STUDENT RECORDS ---")
    for student in students:
        print(
            f'ID: {student["id"]} | Name: {student["name"]} | '
            f'Course/Section: {student["course_section"]} | '
            f'General Average: {student["average"]:.2f}'
        )


def add_student(students):
    student_id = input("Student ID: ").strip()
    if not student_id:
        print("Student ID cannot be empty.")
        return
    if any(student["id"] == student_id for student in students):
        print("That student ID already exists.")
        return

    name = input("Full name: ").strip()
    course_section = input("Course/section: ").strip()
    if not name or not course_section:
        print("Name and course/section cannot be empty.")
        return
    average = read_average("General average (0-100): ")
    if average is None:
        return

    students.append(
        {
            "id": student_id,
            "name": name,
            "course_section": course_section,
            "average": average,
        }
    )
    try:
        save_students(students)
    except OSError as error:
        students.pop()
        print(f"Could not save student records: {error}")
    else:
        print("Student added and saved.")


def find_student(students, student_id):
    return next((student for student in students if student["id"] == student_id), None)


def search_student(students):
    student_id = input("Enter student ID to search: ").strip()
    student = find_student(students, student_id)
    if student is None:
        print("Student not found.")
    else:
        display_students([student])


def update_student(students):
    student_id = input("Enter student ID to update: ").strip()
    student = find_student(students, student_id)
    if student is None:
        print("Student not found.")
        return

    print("Press Enter to keep the current value.")
    name = input(f'Full name [{student["name"]}]: ').strip() or student["name"]
    course_section = (
        input(f'Course/section [{student["course_section"]}]: ').strip()
        or student["course_section"]
    )
    average = read_average(
        f'General average [{student["average"]:.2f}]: ', student["average"]
    )
    if average is None:
        return

    old_values = (student["name"], student["course_section"], student["average"])
    student.update(
        {"name": name, "course_section": course_section, "average": average}
    )
    try:
        save_students(students)
    except OSError as error:
        student["name"], student["course_section"], student["average"] = old_values
        print(f"Could not save student records: {error}")
    else:
        print("Student information updated and saved.")


def main():
    students = load_students()
    print("STUDENT INFORMATION FILE SYSTEM")
    print("Name: De Vera, John Angelo | Section: IV-BSIT C")
    while True:
        print(
            "\n1. Add student\n2. Display all students\n3. Search by ID"
            "\n4. Update student\n5. Exit"
        )
        choice = input("Choose: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            print("Program closed.")
            break
        else:
            print("Invalid menu selection.")


if __name__ == "__main__":
    main()
