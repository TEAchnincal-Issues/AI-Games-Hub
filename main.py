"""AI Games Hub - main menu."""
import tic_tac_toe
import number_guessing
import hangman
import rock_paper_scissors
import guess_the_animal
import escape_room
import re

from utils import new_score, add_result, score_line, ask_int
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



def validate_email(email):
    email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return bool(re.fullmatch(email_regex, email))

def login():
    while True:
        email=input("Enter your email : ")
        password = input("Enter your password")
        if not validate_email(email):
            print("Invalid Email or password")
        else:
            for p in players:
                if p["email"]==email and p["password"]==password:
                    return p

            print("This email not found")
            print("Create account from register")

def register():
    name=input("Enter your name : ")
    age=int(input("Enter your age : "))
    password=input("Enter your password : ")
    
    while True:
        phone = input("Enter phone number: ")
        if len(phone) != 11 or not phone.isdigit():
            print("Phone must contain exactly 11 digits")
        else:
            exist=False
            for p in players:
                if p["phone"]==phone:
                    exist=True
                    break
            if exist==True:
                print("Theres is an account with that phone number")
            else:
                break

    while True:
        email = input("Enter email: ")
        if not validate_email(email):
            print("Invalid Email")
        else:
            exist=False
            for p in players:
                if p["email"]==email:
                    exist=True
                    break
            if exist==True:
                print("This email already has account")
            else:
                break
        
    players.append({
            "name":name,
            "phone":phone,
            "age":age,
            "email":email,
            "password":password,
            "score":new_score() 
        }
    )
    print("Register successfully")

    #save to json file
    save_players(players)

def auth_menu():
    print("\n" + LINE)
    print("AI GAMES HUB".center(40))
    print(LINE)
    print ("""
    1) Login
    2) Register
    0) Exit
""")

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
        ch = int(input("Enter your choice : "))
        if ch == 1:
            current_player = login()
            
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
            register()

        elif ch == 0 :
            print("Good Bye")
            break
        else:
            print("Invalid input")


if __name__ == "__main__":
    main()
