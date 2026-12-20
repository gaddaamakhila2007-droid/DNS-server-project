import csv
import json
import os

FILENAME = "students.csv"

def read_students():
    students = []
    if not os.path.exists(FILENAME):
        return students
    with open(FILENAME, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            students.append(row)
    return students

def write_students(students):
    with open(FILENAME, "w", newline="", encoding="utf-8") as file:
        fieldnames = ["roll_no", "name", "course", "marks"]
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(students)

def add_student():
    students = read_students()
    roll_no = input("Enter Roll No: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")
    students.append({"roll_no": roll_no, "name": name, "course": course, "marks": marks})
    write_students(students)
    print("Student added successfully!")

def view_students():
    students = read_students()
    if not students:
        print("No students found!")
        return
    for s in students:
        print(s)

def search_student():
    students = read_students()
    roll_no = input("Enter Roll No to search: ")
    for s in students:
        if s["roll_no"] == roll_no:
            print("Found:", s)
            return
    print("Student not found!")

def update_student():
    students = read_students()
    roll_no = input("Enter Roll No to update: ")
    for s in students:
        if s["roll_no"] == roll_no:
            s["name"] = input("Enter New Name: ")
            s["course"] = input("Enter New Course: ")
            s["marks"] = input("Enter New Marks: ")
            write_students(students)
            print("Student updated!")
            return
    print("Student not found!")

def delete_student():
    students = read_students()
    roll_no = input("Enter Roll No to delete: ")
    new_list = [s for s in students if s["roll_no"] != roll_no]
    if len(new_list) != len(students):
        write_students(new_list)
        print("Student deleted!")
    else:
        print("Student not found!")

def main():
    while True:
        print("\n--- Student Management System ---")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("Invalid choice!")

if __name__ == "__main__":
    main()
