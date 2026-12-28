"""AI Games Hub - main menu."""
import tic_tac_toe
import number_guessing
import hangman
import rock_paper_scissors
import guess_the_animal
import escape_room


from utils import new_score, add_result, score_line, ask_int
from authentecation import login , register , auth_menu
from file_handler import save_players , load_players
from standing import show_top_players

players=load_players()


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

    print("  7. Standing")
    print("  0. Exit")
    print(LINE)
    print(score_line(score))
    print(LINE)


def main():
    while True:
        auth_menu()
        ch = ask_int("Enter your choice : " , 0 , 2)
        if ch == 1:
            current_player = login(players)
            input("Press Enter to continue...")
            
            print("\nWelcome to AI Games Hub. You play against the computer.")

            while True:
                show_menu(current_player["score"])
                choice=ask_int("Choose a game (0-7): ", 0, len(GAMES)+1)
                if choice == 0:
                    print("\nGoodbye!")
                    break
                if choice == 7:
                    show_top_players(players)
                    continue
                name, module = GAMES[choice - 1]
                if not hasattr(module, "play"):
                    print(f"\n{name} is not ready yet.")
                    continue

                result = module.play(current_player["score"])
                if result == "exit":
                    continue
                add_result(current_player["score"], result)
                save_players(players)
                print(f"\nResult: {result.upper()}")
        elif ch == 2 :
            register(players)

        elif ch == 0 :
            print("Good Bye")
            break
        else:
            print("Invalid input")


if __name__ == "__main__":
    main()
