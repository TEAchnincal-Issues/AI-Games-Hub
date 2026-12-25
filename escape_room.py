from utils import ask_int, ask_choice, ask_difficulty

DESCRIPTION = (
    "Trapped inside a mysterious building, solve 3 puzzle-filled rooms "
    "using up to 2 hints and 3 lives to escape. Supports Easy, Medium, and Hard modes."
)


def print_intro():
    """Print the game description and rules."""
    print("=" * 55)
    print("ESCAPE ROOM")
    print("=" * 55)
    print("Story: You are locked inside a mysterious building.")
    print("Your only way out is to solve puzzles across 3 rooms.")
    print("\nRules:")
    print("- You have 3 lives.")
    print("- Each room has a puzzle and a hint if you need it.")
    print("- Correct answers unlock the next room and increase your streak.")
    print("- Lose all 3 lives before escaping and it is Game Over.")
    print("=" * 55)


def get_rooms_by_difficulty(difficulty):
    """Return 3 rooms based on 'easy', 'medium', or 'hard'."""
    easy_rooms = [
        {
            "name": "Room 1: The Clock Room",
            "story": "You find a frozen wall clock with a note: 'Time is your key.'",
            "question": "How many minutes are in 2 hours?",
            "type": "int",
            "low": 0,
            "high": 500,
            "answer": 120,
            "hint": "One hour has 60 minutes. Multiply it by 2.",
        },
        {
            "name": "Room 2: The Dark Library",
            "story": "An old wooden door has a riddle carved into it.",
            "question": "What has no legs and walks, and has no eyes and cries?",
            "type": "choice",
            "options": ["Cloud", "River", "Wind", "Clock"],
            "answer": "Cloud",
            "hint": "It floats in the sky and brings rain.",
        },
        {
            "name": "Room 3: The Exit Gate",
            "story": "You reached the final door. A keypad blocks your exit.",
            "question": "What is (3 * 5) + 5?",
            "type": "int",
            "low": 0,
            "high": 200,
            "answer": 20,
            "hint": "Multiply 3 by 5 first (15), then add 5.",
        },
    ]

    medium_rooms = [
        {
            "name": "Room 1: The Code Panel",
            "story": "A keypad flickers beside the locked security door.",
            "question": "Complete the sequence: 3, 6, 12, 24, ...",
            "type": "int",
            "low": 0,
            "high": 200,
            "answer": 48,
            "hint": "Each number is multiplied by 2.",
        },
        {
            "name": "Room 2: The Whispering Hall",
            "story": "Four doors show engraved labels. Only one unlocks.",
            "question": "What speaks without a mouth and hears without ears?",
            "type": "choice",
            "options": ["An echo", "A shadow", "A mirror", "A compass"],
            "answer": "An echo",
            "hint": "It bounces back after you shout in a canyon.",
        },
        {
            "name": "Room 3: The Vault Lock",
            "story": "The final lock hums softly. One last calculation stands between you and freedom.",
            "question": "If 12 apples are shared equally among 3 people and each eats 1, how many are left in total?",
            "type": "int",
            "low": 0,
            "high": 50,
            "answer": 9,
            "hint": "Each person gets 4 apples, then loses 1 (3 per person).",
        },
    ]

    hard_rooms = [
        {
            "name": "Room 1: The Secret Lab",
            "story": "A glowing number sequence flashes beside the steel door.",
            "question": "Complete the sequence: 2, 6, 12, 20, ...",
            "type": "int",
            "low": 0,
            "high": 200,
            "answer": 30,
            "hint": "The difference increases by 2 each step (+4, +6, +8, +10).",
        },
        {
            "name": "Room 2: Hall of Mirrors",
            "story": "Four doors display coded words. Only one opens.",
            "question": "What gets bigger the more you take away from it?",
            "type": "choice",
            "options": ["A hole", "Age", "A balloon", "The ocean"],
            "answer": "A hole",
            "hint": "Think about digging dirt out of the ground.",
        },
        {
            "name": "Room 3: The Final Vault",
            "story": "The last lock in the building. One mistake could cost you freedom.",
            "question": "A father is 40 and his son is 10. In how many years will the father be twice as old as his son?",
            "type": "int",
            "low": 0,
            "high": 100,
            "answer": 20,
            "hint": "The age gap is 30 years. He is twice as old when the son turns 30.",
        },
    ]

    diff = str(difficulty).strip().lower()
    if diff == "hard":
        return hard_rooms
    if diff == "medium":
        return medium_rooms
    return easy_rooms


def play(score):
    """Main game loop called by the Games Hub."""
    print_intro()

    difficulty = ask_difficulty()
    rooms = get_rooms_by_difficulty(difficulty)

    lives = 3
    hints_left = 2
    solved_rooms = 0

    room_index = 0
    while room_index < len(rooms) and lives > 0:
        room = rooms[room_index]
        print("\n" + "-" * 50)
        print(f"{room['name']}  [{difficulty.title()}]")
        print(f"Lives: {lives} | Hints: {hints_left} | Rooms solved: {solved_rooms}/3")
        print(room["story"])
        print("-" * 50)

        if hints_left > 0:
            want_hint = ask_choice("Use a hint before answering? ", ["Yes", "No"])
            if want_hint == "Yes":
                print(f"Hint: {room['hint']}")
                hints_left -= 1

        print(f"\nPuzzle: {room['question']}")

        if room["type"] == "int":
            user_answer = ask_int(
                f"Enter a number ({room['low']}-{room['high']}): ",
                room["low"],
                room["high"],
            )
            is_correct = user_answer == room["answer"]
        else:
            user_answer = ask_choice("Choose an option: ", room["options"])
            is_correct = user_answer == room["answer"]

        if is_correct:
            solved_rooms += 1
            room_index += 1
            print(f"Correct! Room unlocked ({solved_rooms}/3).")
        else:
            lives -= 1
            print(f"Wrong answer! Lives remaining: {lives}")

    print("\n" + "=" * 55)
    if room_index == len(rooms) and lives > 0:
        print("Congratulations! You escaped the mysterious building.")
        print(f"Rooms solved: {solved_rooms}/3 | Lives left: {lives}")
        print("=" * 55)
        return "win"

    print("You ran out of lives. Trapped inside! (Game Over)")
    print(f"Rooms solved: {solved_rooms}/3")
    print("=" * 55)
    return "loss"
