
import csv
import os

FILE_NAME = "students.csv"


# Add Student
def add_student():
    name = input("Enter student name: ")
    rollno = input("Enter roll number: ")
    branch = input("Enter branch: ")

    is_empty = (
        not os.path.exists(FILE_NAME)
        or os.path.getsize(FILE_NAME) == 0
    )

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        if is_empty:
            writer.writerow(["Name", "Roll Number", "Branch"])

        writer.writerow([name, rollno, branch])

    print("Student added successfully!")


# Search Student
def search_student():
    search_rollno = input("Enter roll number to search: ")

    if not os.path.exists(FILE_NAME):
        print("No student records found!")
        return

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if row[1] == search_rollno:
                print("Student Found!")
                print("Name:", row[0])
                print("Roll Number:", row[1])
                print("Branch:", row[2])
                return

    print("Student not found!")


# Delete Student
def delete_student():
    delete_rollno = input("Enter roll number to delete: ")

    if not os.path.exists(FILE_NAME):
        print("No student records found!")
        return

    students = []

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.reader(file)
        header = next(reader, None)

        if header is None:
            print("No student records found!")
            return

        students.append(header)

        for row in reader:
            if row[1] != delete_rollno:
                students.append(row)

    if len(students) == 1:
        print("Student not found!")
        return

    with open(FILE_NAME, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(students)

    print("Student deleted successfully!")


# Main Menu
while True:
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Add Student")
    print("2. Search Student")
    print("3. Delete Student")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        search_student()

    elif choice == "3":
        delete_student()

    elif choice == "4":
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Try again.")
