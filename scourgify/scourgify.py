import csv
import sys

def main():
    check_command_line_arguments()
    students = []

# read old file and split name into first and last names
    try:
        with open(sys.argv[1], "r") as BeforeCsvFile:
            reader = csv.DictReader(BeforeCsvFile)
            for row in reader:
                last_name, first_name = row["name"].split(",")
                house = row["house"]
                students.append({"first": first_name.strip(), "last": last_name.strip(), "house": house})

# return an error if csv file is not found
    except FileNotFoundError:
        sys.exit(f"Could not read {sys.argv[1]}")

    create_new_file(students)

# Check command line arguments to accept exactly 2 arguments
def check_command_line_arguments():
    if len(sys.argv) < 3:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 3:
        sys.exit("Too many command-line arguments")

# create new file and append old file to the new file in the other of first, last and house
def create_new_file(students):
    with open(sys.argv[2], "w") as AfterCsvFile:
        writer = csv.DictWriter(AfterCsvFile, fieldnames=["first", "last", "house"])
        writer.writerow({"first": "first", "last": "last", "house": "house"})
        for row in students:
            writer.writerow({"first": row["first"], "last": row["last"], "house":row["house"]})

if __name__ == "__main__":
    main()
