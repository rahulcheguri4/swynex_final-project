
import json
import os


DATA_FOLDER = "data"
DATA_FILE = os.path.join(DATA_FOLDER, "students.json")


class StudentManagementSystem:

    def __init__(self):
        os.makedirs(DATA_FOLDER, exist_ok=True)

        if not os.path.exists(DATA_FILE):
            with open(DATA_FILE, "w") as file:
                json.dump([], file)

    def load_students(self):
        try:
            with open(DATA_FILE, "r") as file:
                students = json.load(file)

            if not isinstance(students, list):
                raise ValueError("Invalid student data format.")

            return students

        except json.JSONDecodeError:
            print("Error: Student data file is corrupted.")
            return []

        except OSError as error:
            print(f"File error: {error}")
            return []

    def save_students(self, students):
        try:
            with open(DATA_FILE, "w") as file:
                json.dump(students, file, indent=4)

            return True

        except OSError as error:
            print(f"Unable to save data: {error}")
            return False

    def validate_student(self, name, age, marks):
        if not name.strip():
            raise ValueError("Name cannot be empty.")

        if not age.isdigit():
            raise ValueError("Age must be a number.")

        age = int(age)

        if age < 1 or age > 120:
            raise ValueError("Enter a valid age.")

        try:
            marks = float(marks)
        except ValueError:
            raise ValueError("Marks must be a number.")

        if marks < 0 or marks > 100:
            raise ValueError("Marks must be between 0 and 100.")

        return name.strip(), age, marks

    def add_student(self):
        try:
            name = input("Enter student name: ")
            age = input("Enter student age: ")
            marks = input("Enter student marks: ")

            name, age, marks = self.validate_student(
                name, age, marks
            )

            students = self.load_students()

            for student in students:
                if student["name"].lower() == name.lower():
                    print("Student already exists.")
                    return

            student = {
                "name": name,
                "age": age,
                "marks": marks
            }

            students.append(student)

            if self.save_students(students):
                print("Student added successfully.")

        except ValueError as error:
            print(f"Validation Error: {error}")

    def view_students(self):
        students = self.load_students()

        if not students:
            print("No students found.")
            return

        print("\n--- Student Details ---")

        for student in students:
            print(
                f"Name: {student['name']}, "
                f"Age: {student['age']}, "
                f"Marks: {student['marks']}"
            )

    def search_student(self):
        name = input("Enter student name to search: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        students = self.load_students()

        for student in students:
            if student["name"].lower() == name.lower():
                print("\nStudent Found")
                print("Name:", student["name"])
                print("Age:", student["age"])
                print("Marks:", student["marks"])
                return

        print("Student not found.")

    def delete_student(self):
        name = input("Enter student name to delete: ").strip()

        if not name:
            print("Name cannot be empty.")
            return

        students = self.load_students()

        updated_students = [
            student for student in students
            if student["name"].lower() != name.lower()
        ]

        if len(updated_students) == len(students):
            print("Student not found.")
            return

        if self.save_students(updated_students):
            print("Student deleted successfully.")

    def run(self):
        while True:
            print("\n===== Student Management System =====")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Delete Student")
            print("5. Exit")

            choice = input("Enter your choice: ").strip()

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.delete_student()

            elif choice == "5":
                print("Thank you for using the application!")
                break

            else:
                print("Invalid choice. Please try again.")


if __name__ == "__main__":
    try:
        application = StudentManagementSystem()
        application.run()

    except KeyboardInterrupt:
        print("\nApplication stopped by user.")

    except Exception as error:
        print(f"Unexpected error: {error}")
