fruits = {
    'Apple': 130,
    'Avocado': 50,
    'Banana': 110,
    'Cantaloupe': 50,
    'Grapefruit': 50,
    'Grapes': 60,
    'Honeydew Melon': 50,
    'Kiwifruit': 90,
    'Lemon': 15,
    'Lime': 20,
    'Nectrine': 60,
    'Orange': 80,
    'Peach': 60,
    'Pear': 100,
    'Pineapple': 50,
    'Plums': 70,
    'Strawberries': 50,
    'Tangeries': 50,
    'Sweet Cherries': 100,
    'Watermelon': 80
}

name_of_fruit = input('Item: ').strip().title()

for fruit in fruits:
    if name_of_fruit == fruit:
        print('Calories:', fruits[name_of_fruit])
