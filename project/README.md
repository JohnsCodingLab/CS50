# School Student Management System

[Video Demo](https://youtu.be/ulhDxWC8NrY)

## Overview

This project is a command-line based student management system for AG Modern Primary Secondary School. It allows for the management of student records including adding, removing, editing, and viewing students. Additionally, the data can be saved to and loaded from a JSON file.

## Features

- **Add Student**: Add new student records to the system.
- **Remove Student**: Remove existing student records from the system.
- **Edit Student**: Edit details of existing student records.
- **Get Students**: View all student records.
- **Save**: Save the current student records to a JSON file.
- **Load Data**: Load student records from a JSON file.
- **Quit**: Exit the program, optionally saving data.

## Usage

### Running the Program

To run the program, execute the following command in your terminal:

```sh
python project.py
```

## Menu Options

When you start the program, you will see a menu with the following options:

1. A - Add Student
2. R - Remove Student
3. E - Edit Student
4. G - Get Students
5. S - Save
6. Q - Qui

You can choose an option by entering the corresponding key.

### Adding a Student

To add a student, select the `A` option and provide the following details:

- **Name**
- **Age**
- **Class**
- **Phone**
- **Address**
- **Email**

The house will be randomly assigned from the options: Red, Green, Blue, Yellow.

### Removing a Student

To remove a student, select the `R` option. The system will display the current list of students. Enter the registration number of the student you want to remove.

### Editing a Student

To edit a student, select the `E` option. The system will display the current list of students. Enter the registration number of the student you want to edit. Then, specify the key you want to edit and the new value

### Viewing Students

to view all students, select the `G` option. The system will display the list of current student records.

### Data Validation

The system performs various data validation checks to ensure data integrity:

- **Name**: Must be a non-empty string.
- **Age**: Must be a number between 5 and 20.
- **Class**: Must be a non-empty string.
- **Phone**: Must be an 11-digit number.
- **Email**: Must follow the format example@domain.com.

### Data Persistence

The student records are stored in a JSON file (`students_data.json`). The system loads this file when it starts and saves it when you choose to save or quit.

### Dependencies

The system requires the `tabulate` and `json` libraries. You can install `tabulate` using pip:

```sh
pip install tabulate
```
