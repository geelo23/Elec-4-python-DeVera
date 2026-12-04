# Full Name: De Vera, John Angelo
# Section: IV-BSIT C
# Activity: P8


class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"Hello, my name is {self.name} and I am {self.age} years old.")


class Student(Person):
    def __init__(self, name, age, student_id, course):
        super().__init__(name, age)
        self.student_id = student_id
        self.course = course

    def introduce(self):
        print(
            f"I am student {self.name}, ID {self.student_id}, "
            f"studying {self.course}."
        )


class Teacher(Person):
    def __init__(self, name, age, subject, years_experience):
        super().__init__(name, age)
        self.subject = subject
        self.years_experience = years_experience

    def introduce(self):
        print(
            f"I am teacher {self.name}, I teach {self.subject}, "
            f"and have {self.years_experience} years of experience."
        )


def main():
    people = [
        Student("Raven Abarintos", 20, "2026001", "Information Technology"),
        Teacher("Rhamsus Cagampan", 35, "Python Programming", 10),
        Person("Kim Iverson Deguzman", 28),
    ]

    for person in people:
        person.introduce()


if __name__ == "__main__":
    main()


# Student and Teacher inherit the shared name and age attributes from Person by
# calling super().__init__(). They also add their own attributes and override
# introduce() to provide class-specific introductions. The people list contains
# instances of all three classes, but the same method call works for every item.
# This is polymorphism: each object's own introduce() implementation runs.
