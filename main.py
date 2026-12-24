"""AI Games Hub - main menu."""
import tic_tac_toe
import number_guessing
import hangman
import rock_paper_scissors
import guess_the_animal
import escape_room

from utils import new_score, add_result, score_line, ask_int

GAMES = [
    ("Tic Tac Toe (X-O)", tic_tac_toe),
    ("Number Guessing", number_guessing),
    ("Hangman", hangman),
    ("Rock Paper Scissors", rock_paper_scissors),
    ("Guess the Animal", guess_the_animal),
    ("Escape Room", escape_room),
]

LINE = "=" * 40


def show_menu(score):
    print("\n" + LINE)
    print("AI GAMES HUB".center(40))
    print(LINE)
    for i, (name, module) in enumerate(GAMES, 1):
        print(f"  {i}. {name}")
    print("  0. Exit")
    print(LINE)
    print(score_line(score))
    print(LINE)


def main():
    score = new_score()
    print("\nWelcome to AI Games Hub. You play against the computer.")

    while True:
        show_menu(score)
        choice=ask_int("Choose a game (0-6): ", 0, len(GAMES))

        if choice == 0:
            print("\nGoodbye!")
            break

        name, module = GAMES[choice - 1]
        if not hasattr(module, "play"):
            print(f"\n{name} is not ready yet.")
            continue

        result = module.play(score)
        if result == "exit":
            continue
        add_result(score, result)
        print(f"\nResult: {result.upper()}")


if __name__ == "__main__":
    main()
