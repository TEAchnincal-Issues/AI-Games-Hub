import random
from utils import ask_int, ask_difficulty

def play(score):
    print("===== Number Guessing =====")
    print("Welcome to Number Guessing!")
    print("The computer picks a secret number and you try to find it.")
    print("After every guess it tells you if you are too low or too high.")
    print("You can ask for a hint 2 times, and it will tell you if the number")
    print("is bigger or smaller than your last guess.")
    input("Press Enter to start...")

    difficulty = ask_difficulty()

    if difficulty == "easy":
        low = 1
        high = 10
        attempts = 5
    elif difficulty == "medium":
        low = 1
        high = 50
        attempts = 7
    else:
        low = 1
        high = 100
        attempts = 8

    secret = random.randint(low, high)
    close = max(1, (high - low) // 10)
    hints = 2
    last_guess = None

    print("Guess a number between", low, "and", high)
    print("You have", attempts, "tries.")

    while attempts > 0:
        print()

        if hints > 0:
            print("1. Guess the number")
            print("2. Hint")
            choice = ask_int("Choose 1 or 2: ", 1, 2)
        else:
            print("You have no hints left.")
            print("Now you have to guess the number.")
            choice = 1

        if choice == 2:
            if hints == 0:
                print("You have no hints left.")
            elif last_guess is None:
                print("Guess first, then I can tell you if the number is bigger or smaller.")
            else:
                if secret > last_guess:
                    print("The number is bigger than", last_guess)
                else:
                    print("The number is smaller than", last_guess)
                hints -= 1
                print("Hints left:", hints)
            continue

        guess = ask_int("Enter your guess: ", low, high)
        last_guess = guess

        if guess == secret:
            print("You win! Correct number!")
            return "win"

        elif guess < secret:
            print("Too low!")
        else:
            print("Too high!")

        difference = abs(guess - secret)

        if difference <= close:
            print("Very close!")
        else:
            print("Far away!")

        attempts -= 1
        print("Attempts left:", attempts)

    print("Game Over!")
    print("The number was:", secret)

    return "loss"
