import json
import os

FILE_NAME = "students.json"

class Student:
    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.grade = grade

    def to_dict(self):
        return {
            "id": self.student_id,
            "name": self.name,
            "grade": self.grade
        }


class StudentManager:
    def __init__(self):
        self.students = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(FILE_NAME):
            with open(FILE_NAME, "r") as file:
                data = json.load(file)
                for sid, info in data.items():
                    self.students[sid] = Student(
                        info["id"], info["name"], info["grade"]
                    )

    def save_data(self):
        with open(FILE_NAME, "w") as file:
            json.dump(
                {sid: s.to_dict() for sid, s in self.students.items()},
                file, indent=4
            )

    def add_student(self):
        sid = input("Enter Student ID: ")
        if sid in self.students:
            print("❌ Student ID already exists!")
            return
        name = input("Enter Name: ")
        grade = input("Enter Grade: ")
        self.students[sid] = Student(sid, name, grade)
        self.save_data()
        print("✅ Student added successfully!")

    def update_student(self):
        sid = input("Enter Student ID to update: ")
        if sid not in self.students:
            print("❌ Student not found!")
            return
        name = input("Enter new Name: ")
        grade = input("Enter new Grade: ")
        self.students[sid].name = name
        self.students[sid].grade = grade
        self.save_data()
        print("✅ Student updated successfully!")

    def delete_student(self):
        sid = input("Enter Student ID to delete: ")
        if sid in self.students:
            del self.students[sid]
            self.save_data()
            print("✅ Student deleted!")
        else:
            print("❌ Student not found!")

    def list_students(self):
        if not self.students:
            print("No student records found.")
            return
        print("\n--- Student Records ---")
        print(f"{'ID':<10}{'Name':<20}{'Grade'}")
        print("-" * 40)
        for s in self.students.values():
            print(f"{s.student_id:<10}{s.name:<20}{s.grade}")
        print("-" * 40)


def main():
    manager = StudentManager()

    while True:
        print("\nStudent Management System")
        print("1. Add Student")
        print("2. Update Student")
        print("3. Delete Student")
        print("4. List Students")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            manager.add_student()
        elif choice == "2":
            manager.update_student()
        elif choice == "3":
            manager.delete_student()
        elif choice == "4":
            manager.list_students()
        elif choice == "5":
            print("👋 Exiting program.")
            break
        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    main()
