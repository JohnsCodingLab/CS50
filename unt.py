from tabulate import tabulate
import random
import re
import json


class StudentManager:
    next_student_id = 1

    def validate_name(self, name):
        if not name.strip():
            raise ValueError("Name must be a non-empty string")
        return name.strip()

    def validate_age(self, age):
        if not age.isdigit():
            raise ValueError("Age must be a number")
        if int(age) < 5 or int(age) > 20:
            raise ValueError("Age must be between 5 and 20")
        return int(age)

    def validate_class(self, student_class):
        if not student_class.strip():
            raise ValueError("Class must be a non-empty string")
        return student_class.strip()

    def validate_phone(self, phone):
        if not re.match(r"^\d{11}$", phone):
            raise ValueError("Phone number must be 11 digits")
        return phone.strip()

    def validate_email(self, email):
        if not re.match(r"^\w+@\w+\.\w+$", email):
            raise ValueError(
                "Email must be in the format: davidjmalan@gmail.com or davidjmalan@havard.edu"
            )
        return email.strip()


students = []


def main():
    print(load_data())
    print("\nWelcome to AG Modern Primary Secondary School Student Management System")
    print("Choose from the list of function below to perform a task\n")

    table = [
        {"keys": "A", "action": "Add Student"},
        {"keys": "R", "action": "Remove Student"},
        {"keys": "E", "action": "Edit Student"},
        {"keys": "G", "action": "Get Students"},
        {"keys": "S", "action": "Save"},
        {"keys": "Q", "action": "Quit"},
    ]

    while True:
        print(tabulate(table, headers="keys", tablefmt="rounded_grid"))
        get_user_function()

def load_data():
    try:
        with open("students_data.json", "r") as file:
            global students
            students = json.load(file)
            return("Students data loaded successfully")
    except FileNotFoundError:
        students = []
        return("No data to load")

def get_user_function():
    action = input("Select an action: ").strip().upper()
    if action == "A":
        name = input("Name: ")
        age = input("Age: ")
        student_class = input("Class: ")
        phone = input("Phone: ")
        address = input("Address: ")
        email = input("Email: ")
        house = random.choice(["Red", "Green", "Blue", "Yellow"])
        message = add_student(name, age, student_class, phone, address, email, house)
        print(message)

    elif action == "R":
        if students == []:
            print("\nNo student in the records to remove")
        else:
            print(tabulate(students, headers="keys", tablefmt="rounded_grid"))
            print("\nSelect student by their ID's or Registration Numbers e.g (1 or 2 ...)")

            while True:
                try:
                    _id = int(input("Enter student ID or Registration number: "))
                    message = remove_student(_id)
                    print(message)
                    break
                except ValueError:
                    print("Invalid input try again\n")

    elif action == "E":
        if students == []:
            print("\nNo student in the records to edit")
        else:
            print(tabulate(students, headers="keys", tablefmt="rounded_grid"))
            print("\nSelect student by their ID's or Registration Numbers e.g (1 or 2 ...)")

            while True:
                try:
                    _id = int(input("Enter student ID or Registration number: "))
                    message = edit_student(_id)
                    if message == "Student does not exist check student and try again\n":
                        print(message)
                    else:
                        while True:
                            manager = StudentManager()
                            key = input("Enter the key to edit: ")
                            if key in message:
                                value = input(f"Enter new value for {key}: ")
                                message[key] = value
                                print("Student updated successfully\n")
                                break
                            else:
                                print("Key does not exist\n")
                        break
                except ValueError:
                    print("Invalid input try again\n")

    elif action == "G":
        if students == []:
            print("\nStudents have not been added to the records")
        else:
            print(tabulate(students, headers="keys", tablefmt="rounded_grid"))

    elif action == "S":
        message = save_data()
        print(message)

    elif action == "Q":
        message = save_data()
        print(message)
        print("Quit\n")
        exit()
    else:
        print("Invalid function try again\n")


def add_student(name, age, student_class, phone, address, email, house):
    try:
        manager = StudentManager()
        student_id = len(students) + 1
        name = manager.validate_name(name)
        age = manager.validate_age(age)
        student_class = manager.validate_class(student_class)
        phone = manager.validate_phone(phone)
        email = manager.validate_email(email)

        for student in students:
            if student["reg_no"] == student_id:
                student_id += 1
                break

        student = {
            "reg_no": student_id,
            "name": name,
            "age": age,
            "class": student_class,
            "phone": phone,
            "address": address,
            "email": email,
            "house": house,
        }
        students.append(student)
        return "student added successfully\n"
    except ValueError:
        return "Invalid user input try again\n"


def remove_student(_id):
    for student in students:
        if student["reg_no"] == _id:
            students.remove(student)
            return "Student removed successfully\n"
        else:
            return "Student does not exist check student and try again\n"

def edit_student(_id):
    for student in students:
        if student["reg_no"] == _id:
            return student
        else:
            return "Student does not exist check student and try again\n"


def save_data():
    if students == []:
        return "No data to save\n"
    else:
        with open("students_data.json", "w") as file:
            json.dump(students, file, indent=2)
        return("Data saved successfully\n")


if __name__ == "__main__":
    main()
