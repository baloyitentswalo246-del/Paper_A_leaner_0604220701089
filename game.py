import random

def play_game():
    print("Welcome to the Learning Break Challenge!")
    print("I have chosen a secret number between 1 and 100.")
    print("Try to guess it!")

    secret = random.randint(1, 100)
    attempts = 0

    while True:
        guess = input("Enter your guess: ")

        if not guess.isdigit():
            print("Please enter a valid integer.")
            continue

        guess = int(guess)
        attempts += 1

        if guess < secret:
            print("Too low! Try again.")
        elif guess > secret:
            print("Too high! Try again.")
        else:
            print(f"Correct! The secret number was {secret}.")
            print(f"You guessed it in {attempts} attempts.")
            break
