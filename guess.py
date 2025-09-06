# Number Guessing Game
# The computer picks a random number and the user has to guess it.

import random

print("🎲 Welcome to the Number Guessing Game!")

# computer picks a random number between 1 and 100
secret_number = random.randint(1, 100)
attempts = 0

while True:
    guess = input("Enter your guess (1-100): ")
    attempts += 1

    # validate input
    if not guess.isdigit():
        print("❌ Please enter a valid number!")
        continue

    guess = int(guess)

    if guess < secret_number:
        print("Too low! 📉 Try again.")
    elif guess > secret_number:
        print("Too high! 📈 Try again.")
    else:
        print(f"🎉 Correct! The number was {secret_number}.")
        print(f"You guessed it in {attempts} attempts.")
        break
