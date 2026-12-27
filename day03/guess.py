import random

secret = random.randint(1, 20)
count = 0

while True:
    guess = int(input("Guess: "))
    count = count + 1

    if guess == secret:
        break
    elif guess > secret:
        print("Too high")
    else:
        print("Too low")

print("Correct! You needed", count, "guesses.")