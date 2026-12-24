"""Hangman - Guess the hidden word before your attempts run out."""

import random
from utils import ask_choice, ask_difficulty

WORDS = {
    "easy": [
        {"word": "DATA", "category": "Technology", "hint": "A"},
        {"word": "ROBOT", "category": "Technology", "hint": "R"},
        {"word": "APPLE", "category": "Fruits", "hint": "A"},
        {"word": "OCEAN", "category": "Nature", "hint": "O"},
        {"word": "PIANO", "category": "Music", "hint": "P"},
        {"word": "TRAIN", "category": "Transportation", "hint": "T"},
        {"word": "LIGHT", "category": "Science", "hint": "L"},
        {"word": "PLANT", "category": "Nature", "hint": "P"},
        {"word": "RIVER", "category": "Nature", "hint": "R"},
        {"word": "BREAD", "category": "Food", "hint": "B"},
        {"word": "CLOUD", "category": "Technology", "hint": "C"},
        {"word": "PAPER", "category": "Education", "hint": "P"}
    ],
    "medium": [
        {"word": "PYTHON", "category": "Programming", "hint": "P"},
        {"word": "NEURON", "category": "Biology", "hint": "N"},
        {"word": "MATRIX", "category": "Mathematics", "hint": "M"},
        {"word": "PLANET", "category": "Space", "hint": "P"},
        {"word": "GUITAR", "category": "Music", "hint": "G"},
        {"word": "GARDEN", "category": "Nature", "hint": "G"},
        {"word": "ROCKET", "category": "Space", "hint": "R"},
        {"word": "CASTLE", "category": "Buildings", "hint": "C"},
        {"word": "BRIDGE", "category": "Engineering", "hint": "B"},
        {"word": "FOREST", "category": "Nature", "hint": "F"},
        {"word": "CAMERA", "category": "Technology", "hint": "C"},
        {"word": "PUZZLE", "category": "Games", "hint": "P"}
    ],
    "hard": [
        {"word": "ALGORITHM", "category": "Computer Science", "hint": "A"},
        {"word": "DATABASE", "category": "Technology", "hint": "D"},
        {"word": "PREDICTION", "category": "Artificial Intelligence", "hint": "P"},
        {"word": "AUTOMATION", "category": "Technology", "hint": "A"},
        {"word": "ENCRYPTION", "category": "Cybersecurity", "hint": "E"},
        {"word": "ASTRONOMY", "category": "Space Science", "hint": "A"},
        {"word": "LABYRINTH", "category": "Puzzles", "hint": "L"},
        {"word": "ORCHESTRA", "category": "Music", "hint": "O"},
        {"word": "MICROSCOPE", "category": "Science", "hint": "M"},
        {"word": "ARCHITECT", "category": "Professions", "hint": "A"},
        {"word": "EARTHQUAKE", "category": "Natural Disasters", "hint": "E"},
        {"word": "HYPOTHESIS", "category": "Science", "hint": "H"}
    ],
}

DIFFICULTY_SETTINGS = {
    "easy": {"attempts": 7, "hints": 3},
    "medium": {"attempts": 5, "hints": 2},
    "hard": {"attempts": 4, "hints": 1},
}

ROUNDS = 3
STARTING_SCORE = 15
LINE = "=" * 65

HANGMAN_PICTURES = [
    [],
    [" O"],
    [" O", " |"],
    [" O", "/|"],
    [" O", "/|\\"],
    [" O", "/|\\", "/"],
    [" O", "/|\\", "/ \\"],
]


def show_instructions():
    print(LINE)
    print("HOW TO PLAY".center(65))
    print(LINE)
    print("A secret word is hidden behind dashes.")
    print("Guess a letter or try to guess the full word.")
    print("A starting letter and category are provided.")
    print("Every wrong guess costs 1 point and 1 attempt.")
    print("A hint reveals a letter for 2 points.")
    print("\nSCORING SYSTEM")
    print("- Starting Score: 15 points")
    print("- Wrong Guess: -1 point")
    print("- Get a Hint: -2 points")
    print("- Correct Guess: Keep your remaining points!")
    print(LINE)
    input("\nPress Enter to start...")


def word_display(secret, guessed):
    letters = []

    for letter in secret:
        if letter in guessed:
            letters.append(letter)
        else:
            letters.append("_")

    return " ".join(letters)


def show_header(secret, category, guessed, wrong_letters, wrong_words,
                attempts, hints_left, round_score, wrong_guesses,
                max_attempts):

    print("\n" + LINE)
    print("HANGMAN".center(65))
    print(LINE)

    # Choose the drawing stage
    stage = min(6, round(wrong_guesses * 6 / max_attempts))
    picture = HANGMAN_PICTURES[stage]

    # Game information on the left
    left = [
        f"Attempts Left: {attempts}",
        f"Hints Left: {hints_left}",
        f"Score: {round_score}/{STARTING_SCORE}",
        f"Category: {category}",
        "",
        "WORD:",
        word_display(secret, guessed),
        ""
    ]

    # Character frame on the right
    right = [
        "+------------------+",
        "|     HANGMAN      |",
        "|                  |",
        "|                  |",
        "|                  |",
        "|                  |",
        "+------------------+"
    ]

    # Add the character inside the frame
    for i in range(len(picture)):
        right[i + 2] = "|" + picture[i].center(18) + "|"

    # Display both sides
    for i in range(len(right)):
        text = left[i] if i < len(left) else ""
        print(f"  {text:<30} {right[i]}")

    if wrong_letters:
        print("\nWrong Letters:", ", ".join(sorted(wrong_letters)))

    if wrong_words:
        print("Wrong Words:", ", ".join(sorted(wrong_words)))

    print(LINE)


def is_solved(secret, guessed):
    for letter in secret:
        if letter not in guessed:
            return False

    return True


def get_letter(guessed):
    while True:
        letter = input("\nEnter a letter: ").strip().upper()

        if len(letter) == 1 and letter.isalpha():
            if letter in guessed:
                print("You already tried that letter.")
                continue

            return letter

        print("Please enter one letter only.")


def reveal_hint(secret, guessed):
    remaining = []

    for letter in secret:
        if letter not in guessed:
            remaining.append(letter)

    letter = random.choice(remaining)

    print(f"\nHint: The word contains the letter '{letter}'.")
    return letter


def play_round(word_data, difficulty):
    secret = word_data["word"]
    category = word_data["category"]
    starting_letter = word_data["hint"]

    settings = DIFFICULTY_SETTINGS[difficulty]

    attempts = settings["attempts"]
    max_attempts = attempts
    hints_left = settings["hints"]

    guessed = {starting_letter}
    wrong_letters = set()
    wrong_words = set()

    round_score = STARTING_SCORE
    gave_up = False

    print("\n" + LINE)
    print("NEW WORD".center(65))
    print(LINE)

    print(f"\nThe word has {len(secret)} letters.")
    print(f"Category: {category}")
    print(f"Starting letter: {starting_letter}")

    while attempts > 0 and not is_solved(secret, guessed):

        wrong_guesses = len(wrong_letters) + len(wrong_words)

        show_header(
            secret, category, guessed, wrong_letters, wrong_words,
            attempts, hints_left, round_score,
            wrong_guesses, max_attempts
        )

        options = ["Guess a Letter", "Guess the Full Word"]

        if hints_left > 0:
            options.append("Get a Hint")

        options.append("Give Up")

        choice = ask_choice("What would you like to do? ", options)

        if choice == "Guess a Letter":

            letter = get_letter(guessed | wrong_letters)

            if letter in secret:
                guessed.add(letter)
                print(f"\nGood! '{letter}' is in the word.")

            else:
                wrong_letters.add(letter)
                attempts -= 1
                round_score = max(0, round_score - 1)
                print(f"\nWrong! '{letter}' is not in the word.")

        elif choice == "Guess the Full Word":

            full_guess = input("\nEnter the full word: ").strip().upper()

            if full_guess == secret:
                guessed.update(secret)
                print("\nExcellent! You guessed the full word!")

            elif full_guess in wrong_words:
                print("\nYou already tried this word.")

            else:
                wrong_words.add(full_guess)
                attempts -= 1
                round_score = max(0, round_score - 1)
                print("\nWrong word! Try again.")

        elif choice == "Get a Hint":

            hints_left -= 1
            round_score = max(0, round_score - 2)

            letter = reveal_hint(secret, guessed)
            guessed.add(letter)

        else:
            gave_up = True
            print("\nYou gave up this round.")
            break

    print("\n" + "-" * 65)

    if is_solved(secret, guessed):
        print("Correct! You guessed the word!")
        print(f"The word was: {secret}")
        print(f"You earned: {round_score} points.")
        print("-" * 65)
        return True, round_score

    if gave_up:
        print("You gave up this round.")
    else:
        print("You ran out of attempts!")

    print(f"The correct word was: {secret}")
    print("You earned: 0 points.")
    print("-" * 65)

    return False, 0


def show_summary(results, total_score):
    print("\n" + LINE)
    print("GAME SUMMARY".center(65))
    print(LINE)

    won = 0

    for result in results:
        if result["solved"]:
            won += 1

    print(f"\nWords Guessed: {won}/{ROUNDS}")
    print(f"Total Game Score: {total_score}/{ROUNDS * STARTING_SCORE}")

    print("\nYour Results:")

    for index, result in enumerate(results, 1):
        status = "Correct" if result["solved"] else "Not Guessed"

        print(
            f"{index}. {result['word']:<12} "
            f"{status:<12} {result['score']} points"
        )

    print("\n" + LINE)

    if won == ROUNDS:
        print("Amazing! Perfect game!")
    elif won >= 2:
        print("Great job! You did really well!")
    elif won == 1:
        print("Good try! Keep practicing!")
    else:
        print("Keep learning and try again!")

    print(LINE)


def play(score):
    print("\n" + LINE)
    print("WELCOME TO HANGMAN".center(65))

    show_instructions()

    difficulty = ask_difficulty()

    print("\n" + LINE)
    print(f"Difficulty: {difficulty.upper()}")
    print(LINE)

    words = random.sample(WORDS[difficulty], ROUNDS)

    results = []
    total_score = 0

    for index, word in enumerate(words, 1):

        print(f"\n\nROUND {index} OF {ROUNDS}")

        solved, round_score = play_round(word, difficulty)

        total_score += round_score

        results.append({
            "word": word["word"],
            "solved": solved,
            "score": round_score
        })

        if index < ROUNDS:
            input("\nPress Enter for the next word...")

    show_summary(results, total_score)

    won = 0

    for result in results:
        if result["solved"]:
            won += 1

    if won >= 2:
        return "win"
    elif won == 1:
        return "draw"
    else:
        return "loss"
