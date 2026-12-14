
import json
import os

FILE = "students.json"


def load_students():
    if os.path.exists(FILE):
        with open(FILE, "r") as file:
            return json.load(file)
    return []


def save_students(students):
    with open(FILE, "w") as file:
        json.dump(students, file, indent=4)


def add_student(students):
    name = input("Enter student name: ")
    roll = input("Enter roll number: ")

    try:
        marks = float(input("Enter marks: "))
        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return
    except ValueError:
        print("Please enter valid marks.")
        return

    if any(s["roll"] == roll for s in students):
        print("Roll number already exists!")
        return

    students.append({
        "name": name,
        "roll": roll,
        "marks": marks
    })

    save_students(students)
    print("Student added successfully!")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    for student in students:
        print(
            f"Name: {student['name']} | "
            f"Roll: {student['roll']} | "
            f"Marks: {student['marks']}"
        )


def search_student(students):
    roll = input("Enter roll number: ")

    for student in students:
        if student["roll"] == roll:
            print(student)
            return

    print("Student not found.")


def update_student(students):
    roll = input("Enter roll number to update: ")

    for student in students:
        if student["roll"] == roll:
            name = input("Enter new name: ")

            try:
                marks = float(input("Enter new marks: "))
                if not 0 <= marks <= 100:
                    print("Marks must be between 0 and 100.")
                    return
            except ValueError:
                print("Invalid marks.")
                return

            student["name"] = name
            student["marks"] = marks
            save_students(students)
            print("Student updated!")
            return

    print("Student not found.")


def delete_student(students):
    roll = input("Enter roll number to delete: ")

    for student in students:
        if student["roll"] == roll:
            students.remove(student)
            save_students(students)
            print("Student deleted!")
            return

    print("Student not found.")


def average_marks(students):
    if not students:
        print("No student records available.")
        return

    average = sum(s["marks"] for s in students) / len(students)
    print(f"Average marks: {average:.2f}")


def main():
    students = load_students()

    while True:
        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Average Marks")
        print("7. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            search_student(students)
        elif choice == "4":
            update_student(students)
        elif choice == "5":
            delete_student(students)
        elif choice == "6":
            average_marks(students)
        elif choice == "7":
            print("Thank you!")
            break
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
