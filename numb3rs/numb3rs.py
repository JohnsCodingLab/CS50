import re
import sys


def main():
    print(validate(input("IPv4 Address: ")))

def validate(ip):
    if not re.match(r"^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+$", ip):
        return False
    for number in ip.split("."):
        if int(number) < 0 or int(number) > 255:
            return False
    return True


if __name__ == "__main__":
    main()
