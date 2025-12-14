def main():
    print(get_fraction('Fraction: '))

def get_fraction(prompt):
    while True:
        try:
            x, y = input(prompt).split('/')
            percentage = int(x) / int(y) * 100
            fraction = int(x) / int(y)
            if 0 <= fraction <= 0.1:
                return('E')
            elif 0.9 <= fraction <= 1:
                return('F')
            elif 0.1 < fraction < 0.9:
                return str(round(percentage)) + '%'
        except ValueError:
            print('Incorrect values try again')
        except ZeroDivisionError:
            print("you can't divide by zero try again")

main()
