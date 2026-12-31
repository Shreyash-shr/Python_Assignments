# Guessing Game
from random import randint

#Generate a random number between 1 and 10.
#Keep asking the user to guess until they get it right.
#Use a loop, conditionals, and functions.



def guessing_game():
    number = randint(1, 10)
    while True:
        guess = int(input("Guess a number between 1 and 10: "))
        if guess == number:
            print("Congratulations! You guessed the number.")
            break
        else:
            print("Sorry, that's not the number. Try again.")

guessing_game()