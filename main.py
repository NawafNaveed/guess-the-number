# Guess the Number
import random

n = random.randint(1,100)

while True:
    userChoise = input("Guess the Number or Quit(Q) ")
    if userChoise == "Q":
        break
    userChoise = int(userChoise)
    if n == userChoise:
        print("Success: Correct Guess")
        break
    elif userChoise > n:
        print("You Number was to big... Guess Again ")
    else:
        print("You Number was to small... Guess Again ")

