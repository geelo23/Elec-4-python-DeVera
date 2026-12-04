# Full Name: De Vera, John Angelo
# Section: IV-BSIT C
# Activity: P7


class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = None
        self.set_grade(grade)

    def get_grade(self):
        return self.__grade

    def set_grade(self, grade):
        if not isinstance(grade, (int, float)) or isinstance(grade, bool):
            raise ValueError("Grade must be a number from 0 to 100.")
        if not 0 <= grade <= 100:
            raise ValueError("Grade must be from 0 to 100.")
        self.__grade = float(grade)

    def update_information(self, name=None, grade=None):
        if grade is not None:
            self.set_grade(grade)
        if name is not None and name.strip():
            self.name = name.strip()

    def display_information(self):
        print(
            f"ID: {self.student_id} | Name: {self.name} | "
            f"Grade: {self.get_grade():.2f}"
        )


class Subject:
    def __init__(self, code, name):
        self.code = code
        self.name = name

    def display(self):
        return f"{self.code} - {self.name}"


class Section:
    def __init__(self, course_section, subject):
        self.course_section = course_section
        self.subject = subject
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def list_students(self):
        print(
            f"\nSection: {self.course_section} | Subject: {self.subject.display()}"
        )
        if not self.students:
            print("No students enrolled.")
            return
        for student in self.students:
            student.display_information()


def main():
    programming = Subject("ELEC4", "Python Programming")
    section = Section("BSIT-3A", programming)

    section.add_student(Student("2026001", "Raven Abarintos", 90))
    section.add_student(Student("2026002", "Rhamsus Cagampan", 87.5))
    section.add_student(Student("2026003", "Kim Iverson Deguzman", 93))

    section.students[1].update_information(name="Bea Santos Cruz", grade=91)
    section.list_students()


if __name__ == "__main__":
    main()
