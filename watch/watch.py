import re
import sys


def main():
    print(parse(input("HTML: ")))


def parse(s):
    if re.search(r"<iframe .*></iframe>", s):
        matches = re.search(r"https?://(?:www\.)?youtube\.com/embed/(\w+)", s)
        if matches:
            return (f"https://youtu.be/{matches.group(1)}")
    return None

if __name__ == "__main__":
    main()
