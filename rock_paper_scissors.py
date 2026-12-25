
"""
يا جماعة، عشان اللعبة تستخدم ألوان في الـ Terminal، محتاجين كلنا ننزل مكتبة colorama.

شغّلوا الأمر ده في الـ Terminal:

pip install colorama

"""


import random as rd
from utils import ask_choice, ask_difficulty 
from colorama import init, Back, Style

init(autoreset=True)

desc="""
🎮 **Welcome to Rock, Paper, Scissors!**

Get ready to challenge the computer in this classic game!

**How to Play:**
- 🪨 Rock beats Scissors.
- 📄 Paper beats Rock.
- ✂️ Scissors beats Paper.

**Game Rules:**
- Choose Rock, Paper, or Scissors.
- The computer will randomly make its choice.
- Both choices will be compared to determine the winner.
- If both choices are the same, it's a tie!

🏆 **Let's see if you can beat the computer. Good luck!**
"""



li = ["Rock" , "Paper" , "Scissors"]

DIFFICULTY_SETTINGS = {
    "easy": [3,2],
    "medium": [5,3],
    "hard": [7,5]
}


def get_computer_choice():
    return rd.choice(li)



def get_round_result(player_choice , computer_choice):
    res=""
    if player_choice=="Rock" and computer_choice=="Rock":
        res="draw"
    elif player_choice=="Rock" and computer_choice=="Paper":
        res="loss"
    elif player_choice=="Rock" and computer_choice=="Scissors":
        res="win"
    elif player_choice=="Paper" and computer_choice=="Paper":
        res="draw"
    elif player_choice=="Paper" and computer_choice=="Scissors":
        res="loss"
    elif player_choice=="Paper" and computer_choice=="Rock":
        res="win"
    elif player_choice=="Scissors" and computer_choice=="Scissors":
        res="draw"
    elif player_choice=="Scissors" and computer_choice=="Rock":
        res="loss"
    elif player_choice=="Scissors" and computer_choice=="Paper":
        res="win"

    return res

def display_round_result(round_number, player_choice,computer_choice, result,player_wins, computer_wins):

    print(f"""
====================================
             ROUND {round_number}
====================================

Your Choice     : {player_choice}
Computer Choice : {computer_choice}

Result          : {result.upper()}

------------------------------------
          CURRENT SCORE
------------------------------------
You             : {player_wins}
Computer        : {computer_wins}
====================================
""")

def start():
    print(desc)
    
    difficulty = ask_difficulty()

    num_of_rounds = DIFFICULTY_SETTINGS[difficulty][0]
    target = DIFFICULTY_SETTINGS[difficulty][1]

    print(f"""
====================================
       ROCK - PAPER - SCISSORS
====================================

Difficulty     : {difficulty.upper()}
Maximum Rounds : {num_of_rounds}
Wins Needed    : {target}

------------------------------------
          LET'S PLAY!
------------------------------------
""")
    return num_of_rounds,target


def play(score):

    num_of_rounds,target=start()
    player_wins = 0
    computer_wins = 0
    round_number = 1

    while num_of_rounds > 0:

        player_choice =  ask_choice("Choose : " , li)
        computer_choice = get_computer_choice()
        res=get_round_result(player_choice,computer_choice)

        if res == "win":
            player_wins+=1
        elif res == "loss":
            computer_wins+=1

        display_round_result(round_number, player_choice,computer_choice, res,player_wins, computer_wins)
       
        
        if player_wins >= target or computer_wins >= target :
            break
        round_number += 1
        num_of_rounds-=1

    display_final_result(player_wins, computer_wins, target)

    if player_wins >= target:
        return "win"

    elif computer_wins >= target:
        return "loss"

    else:
        return "draw"

def display_final_result(player_wins, computer_wins, target):

    print("""
====================================
             GAME OVER
====================================
""")

    if player_wins >= target:
        print(Back.GREEN + "             YOU WON!             ")
    elif computer_wins >= target:
        print(Back.RED + "             YOU LOST!            ")
    else:
        print(Back.YELLOW + "           IT'S A DRAW!           ")

    print(f"""
------------------------------------
           FINAL SCORE
------------------------------------
You             : {player_wins}
Computer        : {computer_wins}
Required Wins   : {target}
====================================
""")