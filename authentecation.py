import re
from utils import ask_int, new_score
from file_handler import save_players


LINE = "=" * 40

email_regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'


def auth_menu():
    print("\n" + LINE)
    print("AI GAMES HUB".center(40))
    print(LINE)
    print ("""
    1) Login
    2) Register
    0) Exit
""")

def validate_email(email):
    return bool(re.fullmatch(email_regex, email))

def login(players):
    print("If you do not have account ,please register first...")
    print("""
1)Email
2)User name
""")
    ch = ask_int("choose login way : " ,1,2)
    if ch == 1:
        while True:
            email=input("Enter your email : ")
            if not validate_email(email):
                print("Invalid Email")
            else:
                password = input("Enter your password : ")
                exist = False
                for p in players:
                    if p["email"]==email and p["password"]==password:
                        print("login successfully ....")
                        exist =  True
                        return p
                if exist == False :
                    print("Invalid email or password")

    elif ch == 2 :
        while True:
            user_name=input("Enter your user name : ")
            password = input("Enter your password : ")
            exist = False
            for p in players:
                if p["name"]==user_name and p["password"]==password:
                    print("login successfully ....")
                    exist=True
                    return p
            if exist == False :
                print("Invalid name or password")
                



def register(players):
    name=input("Enter your name : ")
    password=input("Enter your password : ")
    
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
            "email":email,
            "password":password,
            "score":new_score() 
        }
    )
    print("Register successfully...")
    input("Press Enter to login...")

    #save to json file
    save_players(players)

