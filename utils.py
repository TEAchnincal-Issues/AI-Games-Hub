"""Shared helpers for every game in AI Games Hub."""


def new_score():
    """A simple counter of the player's results."""
    return {"wins": 0, "losses": 0, "draws": 0}


def add_result(score, result):
    """Add one result to the score. result is "win", "loss" or "draw"."""
    if result == "win":
        score["wins"] += 1
    elif result == "loss":
        score["losses"] += 1
    elif result == "draw":
        score["draws"] += 1


def score_line(score):
    played = score["wins"] + score["losses"] + score["draws"]
    return (f"  Wins {score['wins']}  |  Losses {score['losses']}  |  Draws {score['draws']}"
            f"   (played {played})")


def ask_int(prompt, low, high):
    """Read a whole number between low and high. Keeps asking until it is valid."""
    while True:
        raw = input(prompt).strip()
        if raw.lstrip("-").isdigit():
            value = int(raw)
            if low <= value <= high:
                return value
        print(f"  Please enter a number from {low} to {high}.")


def ask_choice(prompt, options):
    """Show numbered options and return the chosen one."""
    for i, option in enumerate(options, 1):
        print(f"  {i}. {option}")
    return options[ask_int(prompt, 1, len(options)) - 1]


def ask_difficulty():
    """Easy / Medium / Hard."""
    print("\nDifficulty:")
    return ask_choice("Choose difficulty: ", ["Easy", "Medium", "Hard"]).lower()
