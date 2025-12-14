long_word = input('input: ')
vowels = ['a', 'e', 'i', 'o', 'u']
print('Output: ', end='')
for letter in long_word:
    if letter.casefold() not in vowels:
        print(letter, end='')

print()
