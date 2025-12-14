import sys
from tabulate import tabulate
import csv

def main():
    check_arguments()
    pizza = []

    try:
        with open(sys.argv[1], "r") as csvFile:
            reader = csv.reader(csvFile)
            for row in reader:
                pizza.append(row)
    except FileNotFoundError:
        sys.exit("File does not exist")

    table = pizza[1:]
    header = pizza[0]
    print(tabulate(table, header, tablefmt="grid"))

def check_arguments():
    if len(sys.argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(sys.argv) > 2:
        sys.exit("Too many command-line arguments")
    if ".csv" not in sys.argv[1]:
        sys.exit("Not a CSV file")




if __name__ == "__main__":
    main()
