import random
num = random.randint(1,5)
tries = 0
while True:
    guess = int(input("Enter your guess number"))
    if guess == num:
        print("--GAME OVER--")
        tries = tries + 1
        break
    elif guess < num:
        print("Guess two greater than")
        tries = tries + 1
    elif guess > num:
        print("Guess two less than")
        tries = tries + 1
print(f"Tries = {tries}")
    