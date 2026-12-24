"""Guess the Animal Game."""
import random
import re
from animal_data import ANIMALS
from utils import ask_choice, ask_difficulty, ask_int

ANIMALS_PER_GAME=5
STARTING_SCORE=15
DIFFICULTY_SETTINGS={
    "easy":{"attempts":5,"clues":3,"hints":2},
    "medium":{"attempts":4,"clues":4,"hints":2},
    "hard":{"attempts":3, "clues":5, "hints": 1}
}
LINE="="*60
def normalize_text(text):
    return re.sub(r"[^a-z]", "", text.lower())

def is_correct_guess(guess, animal):
    accepted_answers=[animal["name"]]+animal["aliases"]
    normalized_guess=normalize_text(guess)
    return any(normalized_guess==normalize_text(answer)
        for answer in accepted_answers)

def show_instructions():
    print(LINE)
    print("HOW TO PLAY".center(55))
    print(LINE)
    print("Guess the animal using the information provided.")
    print("You can reveal more clues or request extra hints.")
    print("You can guess the animal at any time.")
    print("\nSCORING SYSTEM")
    print("- Starting Score: 15 points")
    print("- Continue: -1 point")
    print("- Get a Hint: -2 points")
    print("- Wrong Guess: -2 points")
    print("- Correct Guess: Keep your remaining points!")
    print(LINE)
    input("\nPress Enter to start...")

def show_header(attempts, clues_left, hints_left, round_score):
    print("\n"+LINE)
    print("GUESS THE ANIMAL".center(55))
    print(LINE)
    print(f"Attempts: {attempts} | "
        f"Clues Left: {clues_left} | "
        f"Hints Left: {hints_left}  | " 
        f"Round Score: {round_score}/{STARTING_SCORE}")
    print("-"*55)

def show_clue(clue):
    print(f"\n{clue}")

def show_hint(hint):
    print(f"\nHint: {hint}")

def get_player_guess():
    while True:
        guess=input("\nEnter your guess: ").strip()
        if guess:
            return guess
        print("Please enter an animal name.")

def show_round_result(animal, guessed, round_score):
    print("\n" + "-" * 55)
    if guessed:
        print("Correct! Great job!")
        print(f"The animal was: {animal['name']}")
        print(f"You earned: {round_score} points.")
    else:
        print("You ran out of attempts!")
        print(f"The correct answer was: {animal['name']}")
        print("You earned: 0 points.")
    print("-" * 60)

def play_animal_round(animal, difficulty):
    settings=DIFFICULTY_SETTINGS[difficulty]
    attempts=settings["attempts"]
    total_clues=settings["clues"]
    hints_left=settings["hints"]
    clues=animal["clues"]
    hints=animal["hints"]
    clue_index=0
    hint_index=0
    round_score=STARTING_SCORE
    guessed=False
    print("\n" + LINE)
    print("NEW ANIMAL".center(55))
    print(LINE)
    print("\nI'm thinking of an animal...")
    print("Can you guess what it is?")
    show_clue(clues[clue_index])
    clue_index+=1
    while attempts>0 and not guessed:
        clues_left=total_clues-clue_index
        show_header(attempts, clues_left, hints_left, round_score)
        options=[]
        if clues_left>0:
            options.append("Continue")
        if hints_left>0:
            options.append("Get a Hint")
        options.append("Guess the Animal")
        print("\nWhat would you like to do next?")
        for index, option in enumerate(options, 1):
            print(f"{index}. {option}")
        print("0. Exit")
        choice=ask_int("Choose an option: ", 0, len(options))
        if choice==0:
            confirm=ask_choice("Are you sure you want to exit? ",["Yes", "No"])
            if confirm == "Yes":
                 return None, 0
            continue
        choice = options[choice - 1]
        if choice=="Continue":
            round_score = max(0, round_score-1)
            print("\nYou used 1 point to reveal another clue.")
            print(f"Current Score: {round_score}")
            show_clue(clues[clue_index])
            clue_index += 1
        elif choice == "Get a Hint":
            hints_left -= 1
            round_score = max(0, round_score - 2)
            print("\nYou used 2 points to get a hint.")
            print(f"Current Score: {round_score}")
            show_hint(hints[hint_index])
            hint_index += 1
        elif choice == "Guess the Animal":
            guess = get_player_guess()
            if is_correct_guess(guess, animal):
                guessed = True
                print("\nCorrect answer!")
            else:
                attempts -= 1
                round_score = max(0, round_score - 2)
                print("\nWrong guess!")
                print("You lost 2 points.")
                print(f"Attempts Left: {attempts}")
                print(f"Current Score: {round_score}")
    if not guessed:
        round_score = 0
    show_round_result(animal, guessed, round_score)
    return guessed, round_score

def show_game_summary(results, total_score):
    print("\n" + LINE)
    print("GAME SUMMARY".center(55))
    print(LINE)
    guessed_count=sum( 1 for result in results if result["guessed"])
    print(f"\nAnimals Guessed: {guessed_count}/{ANIMALS_PER_GAME}")
    print(f"Total Game Score: " 
        f"{total_score}/{ANIMALS_PER_GAME * STARTING_SCORE}")
    print("\nYour Results:")
    for index, result in enumerate(results, 1):
        status = "Correct" if result["guessed"] else "Not Guessed"
        print(f"{index}. {result['animal']:<15} "
            f"{status:<15} "
            f"{result['score']} points")
    print("\n" + LINE)
    if guessed_count == ANIMALS_PER_GAME:
        print("Amazing! Perfect game!")
    elif guessed_count>=3:
        print("Great job! You did really well!")
    elif guessed_count == 2:
        print("Good try! Keep practicing!")
    else:
        print("Keep learning and try again!")
    print(LINE)
def play(score):
    print("\n" + LINE)
    print("WELCOME TO GUESS THE ANIMAL".center(55))
    show_instructions()
    difficulty=ask_difficulty()
    print("\n" + LINE)
    print(f"Difficulty: {difficulty.upper()}")
    print(LINE)
    selected_animals=random.sample(ANIMALS[difficulty],ANIMALS_PER_GAME)
    results=[]
    total_score=0
    for index,animal in enumerate(selected_animals, 1):
        print(f"\n\nROUND {index} OF {ANIMALS_PER_GAME}")
        guessed, round_score=play_animal_round(animal,difficulty)
        if guessed is None:
            return "exit"
        total_score += round_score
        results.append({"animal": animal["name"], "guessed": guessed, "score": round_score})
        if index < ANIMALS_PER_GAME:
            input("\nPress Enter for the next animal...")
    show_game_summary(results, total_score)
    guessed_count=sum(1 for result in results if result["guessed"])
    if guessed_count >= 3:
        return "win"
    elif guessed_count == 2:
        return "draw"
    else:
        return "loss"