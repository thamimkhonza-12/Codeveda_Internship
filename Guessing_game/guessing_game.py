import random

def guessing_game():
    secret_number = random.randint(1, 100)
    max_attempts = 5
    attempts = 0

    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")
    print(f"You have {max_attempts} attempts.\n")

    while attempts < max_attempts:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1

            if guess < secret_number:
                print("Too low!\n")
            elif guess > secret_number:
                print("Too high!\n")
            else:
                print(f"🎉 Correct! You guessed the number in {attempts} attempts.")
                return

        except ValueError:
            print("Please enter a valid number.\n")

    print(f"❌ Game over! The correct number was {secret_number}.")


if __name__ == "__main__":
    guessing_game()
