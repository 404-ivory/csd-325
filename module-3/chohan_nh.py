"""Cho-Han, by Al Sweigart al@inventwithpython.com
The traditional Japanese dice game of even-odd.
View this code at https://nostarch.com/big-book-small-python-projects
Tags: short, beginner, game"""

# Modified by Noah Haensel - CSD-325 Module 3.2
# Changes:
# - Changed input prompts to "nh: "
# - Changed house fee from 10% to 12%
# - Added 10 mon bonus notice in intro for rolling a 2 or 7
# - Added 10 mon bonus when dice roll totals 2 or 7

import random, sys

JAPANESE_NUMBERS = {1: 'ICHI', 2: 'NI', 3: 'SAN',
                    4: 'SHI', 5: 'GO', 6: 'ROKU'}

# Added bonus notice to the introduction
print('''Cho-Han, by Al Sweigart al@inventwithpython.com

In this traditional Japanese dice game, two dice are rolled in a bamboo
cup by the dealer sitting on the floor. The player must guess if the
dice total to an even (cho) or odd (han) number.
If you get a 2 or a 7 on a dice roll, you get a 10 mon bonus!
''')

purse = 5000
while True:
    print('You have', purse, 'mon. How much do you bet? (or QUIT)')
    while True:
        pot = input('nh: ')  # Changed prompt to initials
        if pot.upper() == 'QUIT':
            print('Thanks for playing!')
            sys.exit()
        elif not pot.isdecimal():
            print('Please enter a number.')
        elif int(pot) > purse:
            print('You do not have enough to make that bet.')
        else:
            pot = int(pot)
            break

    dice1 = random.randint(1, 6)
    dice2 = random.randint(1, 6)

    print('The dealer swirls the cup and you hear the rattle of dice.')
    print('The dealer slams the cup on the floor, still covering the')
    print('dice and asks for your bet.')
    print()
    print('    CHO (even) or HAN (odd)?')

    while True:
        bet = input('nh: ').upper()  # Changed prompt to initials
        if bet != 'CHO' and bet != 'HAN':
            print('Please enter either "CHO" or "HAN".')
            continue
        else:
            break

    print('The dealer lifts the cup to reveal:')
    print('  ', JAPANESE_NUMBERS[dice1], '-', JAPANESE_NUMBERS[dice2])
    print('    ', dice1, '-', dice2)

    rollIsEven = (dice1 + dice2) % 2 == 0
    if rollIsEven:
        correctBet = 'CHO'
    else:
        correctBet = 'HAN'

    playerWon = bet == correctBet

    if playerWon:
        print('You won! You take', pot, 'mon.')
        purse = purse + pot
        print('The house collects a', pot * 12 // 100, 'mon fee.')  # Changed fee to 12%
        purse = purse - (pot * 12 // 100)
    else:
        purse = purse - pot
        print('You lost!')

    # Added 10 mon bonus for rolling a 2 or 7
    rollTotal = dice1 + dice2
    if rollTotal == 2 or rollTotal == 7:
        print('Your roll totaled', rollTotal, 'so you got a 10 mon bonus!')
        purse = purse + 10

    if purse == 0:
        print('You have run out of money!')
        print('Thanks for playing!')
        sys.exit()
