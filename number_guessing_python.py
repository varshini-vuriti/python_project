import random

def number_guessing_game():
    print("Welcome to the Number Guessing Game!")
    print("I am thinking of a number between 1 and 100.")

    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = input("Enter your guess: ")

        # Validate input (must be a number)
        if not guess.isdigit():
            print("Please enter a valid number between 1 and 100.")
            continue

        guess = int(guess)
        attempts += 1

        # Check guess against secret number
        if guess < secret_number:
            print("Too low! Try again.")
        elif guess > secret_number:
            print("Too high! Try again.")
        else:
            print(f"Congratulations! You guessed the number in {attempts} attempts.")
            break

# Run the game
if __name__ == "__main__":
    number_guessing_game()

