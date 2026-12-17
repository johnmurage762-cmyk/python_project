import random

def play_game():
    number_to_guess = random.randint(1, 100)
    attempts = 0
    guessed_correctly = False

    print("=== Number Guessing Game ===")
    print("I'm thinking of a number between 1 and 100.")

    while not guessed_correctly:
        guess = (input("Enter your guess: "))
        attempts += 1

        if guess < number_to_guess:
            print("Too low!")
        elif guess > number_to_guess:
            print("Too high!")
        else:
            guessed_correctly = True
            print(f"Correct! You got it in {attempts} attempts.")

play_game()