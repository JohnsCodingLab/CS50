import re
import sys

# 9:00 AM to 5:00 PM
# 9 AM to 5 PM

def main():
    print(convert(input("Hours: ")))


def convert(s):
    time_format = re.search(r"^([0-9][0-2]?):?([0-5][0-9])? (AM|PM) to ([0-9][0-2]?):?([0-5][0-9])? (AM|PM)$", s)
    if time_format:
        time_pieces = time_format.groups()
        if int(time_pieces[0]) < 0 or int(time_pieces[0]) > 12 or int(time_pieces[3]) < 0 or int(time_pieces[3]) > 12:
            raise ValueError
        first_time = new_time_format(time_pieces[0], time_pieces[1], time_pieces[2] )
        second_time = new_time_format(time_pieces[3], time_pieces[4], time_pieces[5] )
        return first_time + " to " + second_time
    else:
        raise ValueError


def new_time_format(hour, minute, meridian):
    if meridian == "PM":
        if int(hour) == 12:
            new_hour = 12
        else:
            new_hour = int(hour) + 12
    else:
        if int(hour) == 12:
            new_hour = 0
        else:
            new_hour = int(hour)

    if minute == None:
        new_minute = ":00"
        time = f"{new_hour:02}" + new_minute
    else:
        time = f"{new_hour:02}" + ":" + minute
    return time


if __name__ == "__main__":
    main()
