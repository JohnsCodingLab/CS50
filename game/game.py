import random;

while True:
    try:
        level_number = int(input('Level: '))
        x = random.randint(1, level_number)
        while True:
            guess = int(input('Guess: '))
            if guess == x:
                print('Just right!')
                break
            elif guess < x:
                print('Too small!')
            else:
                print('Too large!')
    except ValueError:
        continue
    break
