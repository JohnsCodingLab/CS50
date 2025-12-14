import json
import os
from project import add_student, remove_student, edit_student, save_data

_id = 1
students = [
    {
        "reg_no": 1,
        "name": "john",
        "age": 12,
        "class": "grade 12",
        "house": "blue",
        "address": "No. 6 church line workers village ashaka CEM",
        "phone": "08033582874",
        "email": "davidjmala@harvard.edu"
    }
]

# Test add student function
def test_add_student():
    name = "john"
    age = '12'
    student_class = "grade 12"
    house = "blue"
    address = "No. 6 church line workers village ashaka CEM"
    phone = "08033582874"
    email = "davidjmala@harvard.edu"

    assert add_student(name, age, student_class, phone, address, email, house) == "student added successfully\n"



def test_edit_student():
    assert edit_student(_id) == {
        "reg_no": 1,
        "name": "john",
        "age": 12,
        "class": "grade 12",
        "house": "blue",
        "address": "No. 6 church line workers village ashaka CEM",
        "phone": "08033582874",
        "email": "davidjmala@harvard.edu"
    }


def test_save_data():
    assert save_data() == "Data saved successfully\n"

    with open("students_data.json", "r") as file:
        data = json.load(file)
        assert data == students


def test_remove_student():
    assert remove_student(_id) == "Student removed successfully\n"

# os.remove("students_data.json")
