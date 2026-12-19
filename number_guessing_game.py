
import random

def number_guessing_game():

    secret_number = random.randint(1, 100)

    print("Welcome to the Number Guessing Game! 🎮")
    print("I have chosen a number between 1 and 100.")

    attempts = 0
    guess = None

    while guess != secret_number:

        guess = int(input("Enter your guess: "))
        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")

        elif guess > secret_number:
            print("Too high! Try again.")

        else:
            print("🏆 Wow! You won the game! 🎉")
            print("You guessed the correct number!")
            print("the number of attempts you took isss:", attempts)


number_guessing_game()
