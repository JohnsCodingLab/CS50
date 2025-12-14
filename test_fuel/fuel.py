def main():
    while True:
        try:
            percent = convert(input("Fraction: "))
        except:
            pass
        else:
            break
    print(gauge(percent))



def convert(fraction):
    x, y = fraction.split("/")
    x, y = int(x), int(y)
    if y == 0:
        raise ZeroDivisionError
    elif x > y:
        raise ValueError
    else:
        return(round((x / y) * 100))


def gauge(percentage):
    if percentage <= 1:
        return("E")
    elif percentage >= 99:
        return("F")
    else:
        return str(f'{percentage}%')


if __name__ == "__main__":
    main()
