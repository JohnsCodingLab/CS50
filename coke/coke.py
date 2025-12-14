price = 50
coins=[25, 10, 5]
totalPaid = 0

while price > 0:
    print('Amount Due:', price)
    pay = int(input('Insert Coin: '))
    if pay in coins:
        price -= pay
change_owed = abs(price)
print('Change Owed:', change_owed)

