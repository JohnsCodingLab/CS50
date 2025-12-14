import random


def main():
    # get level
    level = get_level()
    # get score
    score = simulate_game(level)
    # print score
    print('Score:', score)

def get_level():
    # create an infinite loop
    while True:
        try:
            # get level and return value
            lvl = int(input('Level: '))
            if lvl in [1,2,3]:
                break
        except:
            pass
    return lvl


def generate_integer(level):
    # Generate integer based on level
    if level == 1:
        x = random.randint(0, 9)
        y = random.randint(0, 9)
    elif level == 2:
        x = random.randint(10, 99)
        y = random.randint(10, 99)
    else:
        x = random.randint(100, 999)
        y = random.randint(100, 999)
    return x, y


def simulate_tries(x, y):
    count_tries = 1
    while count_tries <= 3:
        try:
            answer = int(input(f'{x} + {y} = '))
            if answer == (x + y):
                return True
            else:
                count_tries += 1
                print('EEE')
        except:
            count_tries += 1
            print('EEE')
    print(f'{x} + {y} = {x+y}')
    return False


def simulate_game(level):
    count_round = 1
    score = 0
    while count_round <= 10:
        x, y = generate_integer(level)
        response = simulate_tries(x, y)
        if response == True:
            score += 1
        count_round += 1
    return score

if __name__ == "__main__":
    main()
