# Snake and ladder game code

import random

# pos variable will be pointing to the cells
pos = 0

# attempts taken to complete game
attempts = 0

while pos < 100:

    dice = random.randrange(1, 7)
    attempts += 1

    # this block will handle all the values greate than 100
    if pos + dice > 100:
        pos = pos
    else:
        pos = pos + dice

    print("position =====> ", pos)

    if pos == 100:
        print("Game Over ", pos)
        break

    elif pos == 4:
        print("Ladder ", pos)
        pos = 56

    elif pos == 12:
        print("Ladder ", pos)
        pos = 50

    elif pos == 14:
        print("Ladder ", pos)
        pos = 55

    elif pos == 22:
        print("Ladder ", pos)
        pos = 58

    elif pos == 54:
        print("Ladder ", pos)
        pos = 88

    elif pos == 41:
        print("Ladder ", pos)
        pos = 79

    elif pos == 28:
        print("Snake ", pos)
        pos = 10

    elif pos == 37:
        print("Snake ", pos)
        pos = 3

    elif pos == 48:
        print("Snake ", pos)
        pos = 16

    elif pos == 75:
        print("Snake ", pos)
        pos = 32

    elif pos == 96:
        print("Snake ", pos)
        pos = 42

    elif pos == 94:
        print("Snake ", pos)
        pos = 71

print("attempts taken to complete the game = ", attempts)
