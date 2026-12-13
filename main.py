import random

number = random.randint(1, 50)
tries = 0
won = False

print("GUESS THE NUMBER!!!")
print("its a number from 1 to 50 and u get 5 tries lol")

while tries < 5 and won == False:
    guess = int(input("ur guess: "))
    tries = tries + 1

    if guess == number:
        won = True
    else:
        if guess > number:
            far = guess - number
        else:
            far = number - guess

        if far <= 3:
            print("🔥 hot")
        elif far <= 8:
            print("🌡️ warm")
        elif far <= 15:
            print("🥶 cold")
        else:
            print("🧊 ice cold")

        lives = 5 - tries
        print("lives left:", end=" ")
        for i in range(lives):
            print("❤️", end=" ")
        print()

if won == True:
    print("YESSS u got it!!! the number was", number)
else:
    print("u lost :( the number was", number)