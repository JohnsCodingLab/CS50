import re
import sys
import inflect
from datetime import date

p = inflect.engine()

def main():
    try:
        year, month, day = check_birthday(input("Date of Birth: "))
    except:
        sys.exit("Invalid Date")
    get_minutes(year, month, day)


def check_birthday(DOB):
    if re.search(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", DOB):
        year, month, day = DOB.split("-")
    return year, month, day

def get_minutes(year, month, day):
    date_of_birth = date(int(year), int(month), int(day))
    todays_date = date.today()

    diff = todays_date - date_of_birth
    total_minutes = diff.days * 24 * 60

    output = p.number_to_words(total_minutes, andword="")
    print(output.capitalize() + " minutes")


if __name__ == "__main__":
    main()
