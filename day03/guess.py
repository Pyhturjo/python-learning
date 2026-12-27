import random

secret = random.randint(1, 20)
count = 0

while True:
    guess = int(input("Guess: "))
    count+=1
    if guess == secret:
        print(f"Correct! You needed {count} guesses.")
        break
    elif guess > secret:
        print("Too high")
    else:
        print("Too low")
    print(f"Guess left {5-count}")
    if count==5:
        print(f"Game over! The number was {secret}")
        break

