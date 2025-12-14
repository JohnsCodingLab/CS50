def main():
    Time = input("What time is it: ").strip()
    mealTime = convert(Time)
    if 7.0 <= mealTime <= 8.0:
        print("Breakfast Time")
    elif 12.0 <= mealTime <= 13.0:
        print("Lunch Time")
    elif 18.0 <= mealTime <= 19.0:
        print("Dinner Time")
    else:
        return


def convert(time):
    x, y = time.split(":")
    hour = float(x)
    mins = float(y) / 60
    return hour + mins


if __name__ == "__main__":
    main()
