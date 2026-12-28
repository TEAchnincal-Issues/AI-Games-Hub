"""Tic Tac Toe (X-O) with Minimax AI.

Rules:
- Player chooses difficulty: Easy, Medium, or Hard.
- Player chooses symbol: X (goes first) or O.
- Easy: AI plays random valid moves.
- Medium: AI mixes optimal Minimax moves (50%) with random moves (50%).
- Hard: AI plays optimally using Minimax (with alpha-beta pruning).
"""
import random
from utils import ask_int, ask_choice, ask_difficulty, score_line

WIN_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
    (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
    (0, 4, 8), (2, 4, 6),             # diagonals
]


def print_board(board):
    """Display the 3x3 board with numbers 1-9 for empty cells."""
    cells = [board[i] if board[i] != " " else str(i + 1) for i in range(9)]
    print()
    print(f"   {cells[0]} | {cells[1]} | {cells[2]}")
    print("  ---+---+---")
    print(f"   {cells[3]} | {cells[4]} | {cells[5]}")
    print("  ---+---+---")
    print(f"   {cells[6]} | {cells[7]} | {cells[8]}")
    print()


def check_winner(board):
    """Return 'X', 'O', 'draw', or None if the game is still ongoing."""
    for a, b, c in WIN_LINES:
        if board[a] != " " and board[a] == board[b] == board[c]:
            return board[a]
    if " " not in board:
        return "draw"
    return None


def available_moves(board):
    """Return a list of empty cell indices (0-8)."""
    return [i for i, cell in enumerate(board) if cell == " "]


def minimax(board, is_maximizing, ai_symbol, human_symbol, depth, alpha, beta):
    """Return the Minimax score for the current board state."""
    winner = check_winner(board)
    if winner == ai_symbol:
        return 10 - depth
    if winner == human_symbol:
        return depth - 10
    if winner == "draw":
        return 0

    if is_maximizing:
        best = -100
        for move in available_moves(board):
            board[move] = ai_symbol
            value = minimax(board, False, ai_symbol, human_symbol, depth + 1, alpha, beta)
            board[move] = " "
            best = max(best, value)
            alpha = max(alpha, best)
            if beta <= alpha:
                break
        return best
    else:
        best = 100
        for move in available_moves(board):
            board[move] = human_symbol
            value = minimax(board, True, ai_symbol, human_symbol, depth + 1, alpha, beta)
            board[move] = " "
            best = min(best, value)
            beta = min(beta, best)
            if beta <= alpha:
                break
        return best


def get_best_move(board, ai_symbol, human_symbol):
    """Find the optimal move for the AI using Minimax."""
    best_score = -100
    best_moves = []
    for move in available_moves(board):
        board[move] = ai_symbol
        move_score = minimax(board, False, ai_symbol, human_symbol, 0, -100, 100)
        board[move] = " "
        if move_score > best_score:
            best_score = move_score
            best_moves = [move]
        elif move_score == best_score:
            best_moves.append(move)
    return random.choice(best_moves)


def get_ai_move(board, difficulty, ai_symbol, human_symbol):
    """Choose a move based on difficulty level."""
    moves = available_moves(board)
    if difficulty == "easy":
        return random.choice(moves)
    if difficulty == "medium":
        if random.random() < 0.5:
            return get_best_move(board, ai_symbol, human_symbol)
        return random.choice(moves)
    return get_best_move(board, ai_symbol, human_symbol)


def get_player_move(board):
    """Ask the player for a valid empty cell (1-9)."""
    while True:
        choice = ask_int("Choose a cell (1-9): ", 1, 9) - 1
        if board[choice] == " ":
            return choice
        print("  That cell is already taken. Try again.")


def play(score):
    """Play one round of Tic Tac Toe. Returns 'win', 'loss', or 'draw'."""
    print("\n" + "=" * 40)
    print("TIC TAC TOE (X-O)".center(40))
    print("=" * 40)
    print(score_line(score))

    difficulty = ask_difficulty()

    print("\nChoose your symbol (X goes first):")
    human_symbol = ask_choice("Choose symbol (1-2): ", ["X", "O"])
    ai_symbol = "O" if human_symbol == "X" else "X"

    board = [" "] * 9
    current = "X"

    print(f"\nYou are '{human_symbol}' | Computer is '{ai_symbol}' | Level: {difficulty.capitalize()}")
    print_board(board)

    while True:
        if current == human_symbol:
            move = get_player_move(board)
            board[move] = human_symbol
        else:
            move = get_ai_move(board, difficulty, ai_symbol, human_symbol)
            board[move] = ai_symbol
            print(f"Computer chose cell {move + 1}.")

        print_board(board)

        outcome = check_winner(board)
        if outcome is not None:
            if outcome == "draw":
                print("It's a draw!")
                return "draw"
            if outcome == human_symbol:
                print("You win!")
                return "win"
            print("Computer wins!")
            return "loss"

        current = "O" if current == "X" else "X"
