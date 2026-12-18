
import json
from pathlib import Path


class Student:
    DATA_FILE = Path(__file__).resolve().with_name("students.json")
    students = []

    def __init__(self, student_id, name, age, marks):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.marks = marks

    @classmethod
    def load(cls):
        cls.students = []
        if not cls.DATA_FILE.exists():
            return

        try:
            with cls.DATA_FILE.open("r", encoding="utf-8") as data_file:
                records = json.load(data_file)
            for record in records:
                cls.students.append(
                    cls(
                        str(record["student_id"]),
                        str(record["name"]),
                        int(record["age"]),
                        float(record["marks"]),
                    )
                )
        except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
            cls.students = []

    @classmethod
    def save(cls):
        records = [
            {
                "student_id": student.student_id,
                "name": student.name,
                "age": student.age,
                "marks": student.marks,
            }
            for student in cls.students
        ]
        try:
            with cls.DATA_FILE.open("w", encoding="utf-8") as data_file:
                json.dump(records, data_file, indent=2)
            return True
        except OSError:
            return False


class StudentManagement:

    # Add Student
    def add_student(self):
        student_id = input("Enter Student ID: ")

        for student in Student.students:
            if student.student_id == student_id:
                print("Student ID already exists!")
                return

        name = input("Enter Student Name: ")

        try:
            age = int(input("Enter Student Age: "))
            marks = float(input("Enter Student Marks: "))

            if age <= 0 or marks < 0 or marks > 100:
                print("Invalid age or marks!")
                return

        except ValueError:
            print("Please enter valid numeric values!")
            return

        student = Student(student_id, name, age, marks)

        Student.students.append(student)
        Student.save()

        print("Student added successfully!")

    # Display Students
    def display_students(self):

        if not Student.students:
            print("No student record found!")

        else:
            for student in Student.students:
                print("----------------------")
                print("ID:", student.student_id)
                print("Name:", student.name)
                print("Age:", student.age)
                print("Marks:", student.marks)

    # Search Student
    def search_student(self):
        search_id = input("Enter Student ID to search: ")

        for student in Student.students:

            if student.student_id == search_id:
                print("Student Found!")
                print("ID:", student.student_id)
                print("Name:", student.name)
                print("Age:", student.age)
                print("Marks:", student.marks)
                return

        print("Student not found!")

    # Update Student
    def update_student(self):
        search_id = input("Enter Student ID to update: ")

        for student in Student.students:

            if student.student_id == search_id:

                name = input("Enter new name: ")

                try:
                    age = int(input("Enter new age: "))
                    marks = float(input("Enter new marks: "))

                    if age <= 0 or marks < 0 or marks > 100:
                        print("Invalid age or marks!")
                        return

                except ValueError:
                    print("Please enter valid numeric values!")
                    return

                student.name = name
                student.age = age
                student.marks = marks
                Student.save()

                print("Student updated successfully!")
                return

        print("Student not found!")

    # Delete Student
    def delete_student(self):
        search_id = input("Enter Student ID to delete: ")

        for student in Student.students:

            if student.student_id == search_id:
                Student.students.remove(student)
                Student.save()
                print("Student deleted successfully!")
                return

        print("Student not found!")


