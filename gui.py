"""AI Games Hub - colorful GUI. Run:  python gui.py
Uses the data and logic of the existing games; no other file is changed."""
import random
import tkinter as tk

import tic_tac_toe as ttt
import hangman as hm
import rock_paper_scissors as rps
import guess_the_animal as ga
import escape_room as er
from animal_data import ANIMALS
from authentecation import validate_email
from file_handler import load_players, save_players
from utils import add_result, new_score

BG, INK, PANEL = "#1F2340", "#F3EBDD", "#2C3158"
PINK, ORANGE, TEAL, PURPLE = "#B8607E", "#C08552", "#3F8F8B", "#8C7FC4"
GREEN, BLUE, RED = "#5E9470", "#5379AE", "#AD5A62"
COLORS = [PINK, ORANGE, TEAL, PURPLE, GREEN, BLUE]


def font(size):
    return ("Comic Sans MS", size, "bold")


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("🎮 AI Games Hub 🎉")
        self.geometry("820x760")
        self.configure(bg=BG)
        self.players, self.player, self.frame = load_players(), None, None
        self.auth()

    # ---------- helpers ----------
    def screen(self, title, back=True):
        if self.frame:
            self.frame.destroy()
        self.frame = tk.Frame(self, bg=BG)
        self.frame.pack(fill="both", expand=True)
        tk.Label(self.frame, text=title, font=font(24), bg=PANEL, fg=INK,
                 pady=10).pack(fill="x")
        if back:
            self.button("🏠 Home", self.home, RED, width=10).pack(side="bottom", pady=8)
        self.toys()

    def toys(self):
        """A shelf of toys drawn with simple shapes."""
        c = tk.Canvas(self.frame, width=780, height=112, bg=BG, highlightthickness=0)
        c.pack(side="bottom")
        o, r, p = c.create_oval, c.create_rectangle, c.create_polygon
        r(10, 102, 770, 110, fill="#8A6A55", outline="")
        # building blocks
        for x, y, color, letter in [(40, 66, RED, "A"), (78, 66, BLUE, "B"), (59, 30, GREEN, "C")]:
            r(x, y, x + 36, y + 36, fill=color, outline="")
            c.create_text(x + 18, y + 18, text=letter, fill=INK, font=font(16))
        # teddy bear
        for x, y, d in [(183, 28, 22), (223, 28, 22), (188, 36, 52), (182, 72, 64),
                        (170, 84, 24), (234, 84, 24)]:
            o(x, y, x + d, y + d, fill="#A9805F", outline="")
        o(202, 62, 226, 80, fill="#D8BC9B", outline="")
        for x, y in [(203, 53), (220, 53), (211, 65)]:
            o(x, y, x + 6, y + 6, fill=BG, outline="")
        # rocket
        p(390, 8, 372, 44, 408, 44, fill=RED)
        r(372, 44, 408, 90, fill=INK, outline="")
        o(381, 52, 399, 70, fill=BLUE, outline="")
        p(372, 66, 356, 102, 372, 90, fill=ORANGE)
        p(408, 66, 424, 102, 408, 90, fill=ORANGE)
        p(378, 90, 390, 102, 402, 90, fill="#E0B75C")
        # ball
        o(530, 46, 586, 102, fill=TEAL, outline="")
        c.create_arc(530, 46, 586, 102, start=60, extent=60, fill=INK, outline="")
        c.create_arc(530, 46, 586, 102, start=240, extent=60, fill=ORANGE, outline="")
        # dice
        r(680, 56, 726, 102, fill=INK, outline="")
        for x, y in [(690, 66), (716, 66), (703, 79), (690, 92), (716, 92)]:
            o(x - 4, y - 4, x + 4, y + 4, fill=BG, outline="")
        # stars in the sky
        for x, y in [(140, 30), (300, 50), (470, 24), (640, 34), (755, 60)]:
            p(x, y - 9, x + 3, y - 3, x + 9, y, x + 3, y + 3, x, y + 9,
              x - 3, y + 3, x - 9, y, x - 3, y - 3, fill="#E0B75C")

    def label(self, text="", size=14, color=INK):
        w = tk.Label(self.frame, text=text, font=font(size), bg=BG, fg=color,
                     wraplength=740)
        w.pack(pady=5)
        return w

    def button(self, text, command, color=BLUE, parent=None, width=24):
        # A Label acts as the button, so colors also work on macOS
        w = tk.Label(parent or self.frame, text=text, font=font(14), bg=color,
                     fg="white", width=width, pady=7, cursor="hand2")
        w.bind("<Button-1>", lambda e: command())
        w.bind("<Enter>", lambda e: w.config(bg="#6B6F99"))
        w.bind("<Leave>", lambda e: w.config(bg=color))
        return w

    def row(self, items, width=12):
        box = tk.Frame(self.frame, bg=BG)
        box.pack(pady=5)
        for i, (text, command) in enumerate(items):
            self.button(text, command, COLORS[i % 6], box, width).pack(side="left", padx=4)
        return box

    def entry(self, hint="", secret=False):
        if hint:
            self.label(hint, 12)
        e = tk.Entry(self.frame, font=font(14), justify="center", show="●" if secret else "")
        e.pack(pady=3)
        return e

    def difficulty(self, title, start):
        self.screen(title)
        self.label("Pick your level 🚀", 20)
        for text, level, color in [("🐣 Easy", "easy", GREEN), ("🦊 Medium", "medium", ORANGE),
                                   ("🦁 Hard", "hard", RED)]:
            self.button(text, lambda v=level: start(v), color).pack(pady=8)

    def finish(self, result, details=""):
        add_result(self.player["score"], result)
        save_players(self.players)
        self.screen("🏁 Game Over")
        text, color = {"win": ("🏆 YOU WIN! 🎉", GREEN), "loss": ("😅 You lost, try again!", RED),
                       "draw": ("🤝 It's a draw!", ORANGE)}[result]
        self.label(text, 30, color)
        self.label(details, 16)
        if result == "win":  # confetti
            c = tk.Canvas(self.frame, bg=BG, height=300, highlightthickness=0)
            c.pack(fill="x")
            for _ in range(130):
                x, y = random.randint(0, 800), random.randint(0, 280)
                c.create_oval(x, y, x + 12, y + 12, fill=random.choice(COLORS), outline="")

    # ---------- login / home ----------
    def auth(self):
        self.screen("🎈 AI Games Hub 🎈", back=False)
        self.label("Login 🔑", 18)
        who = self.entry("User name or Email")
        password = self.entry("Password", True)
        msg = self.label(color=RED)

        def login():
            for p in self.players:
                if who.get() in (p["name"], p["email"]) and p["password"] == password.get():
                    self.player = p
                    return self.home()
            msg.config(text="Wrong name/email or password 🙈")

        self.row([("Login ▶", login), ("New account ✨", self.signup)], 16)

    def signup(self):
        self.screen("✨ Register", back=False)
        name, email = self.entry("Name"), self.entry("Email")
        password = self.entry("Password", True)
        msg = self.label(color=RED)

        def save():
            if not name.get() or not password.get():
                msg.config(text="Fill in all fields 📝")
            elif not validate_email(email.get()):
                msg.config(text="Invalid Email")
            elif any(p["email"] == email.get() for p in self.players):
                msg.config(text="This email already has an account")
            else:
                self.players.append({"name": name.get(), "email": email.get(),
                                     "password": password.get(), "score": new_score()})
                save_players(self.players)
                self.auth()

        self.row([("Create ✅", save), ("⬅ Back", self.auth)], 16)

    def home(self):
        self.screen(f"🌈 Hi {self.player['name']}! 🌈", back=False)
        s = self.player["score"]
        self.label(f"🏆 Wins {s['wins']}   💔 Losses {s['losses']}   🤝 Draws {s['draws']}", 15)
        games = [("❌⭕ Tic Tac Toe", self.tic_tac_toe), ("🔢 Number Guessing", self.numbers),
                 ("🔤 Hangman", self.hangman), ("✂️ Rock Paper Scissors", self.rock),
                 ("🐾 Guess the Animal", self.animals), ("🗝️ Escape Room", self.escape),
                 ("⭐ Standing", self.standing), ("👋 Logout", self.auth)]
        grid = tk.Frame(self.frame, bg=BG)
        grid.pack(pady=12)
        for i, (text, command) in enumerate(games):
            card = self.button(text, command, COLORS[i % 6], grid, 22)
            card.config(pady=22, font=font(16))
            card.grid(row=i // 2, column=i % 2, padx=9, pady=9)

    def standing(self):
        self.screen("⭐ Top Players ⭐")
        top = sorted(self.players, key=lambda p: p["score"]["wins"], reverse=True)[:5]
        for medal, p in zip(["🥇", "🥈", "🥉", "4️⃣", "5️⃣"], top):
            self.label(f"{medal}  {p['name']} : {p['score']['wins']} Wins", 20)

    # ---------- Tic Tac Toe ----------
    def tic_tac_toe(self):
        def choose(level):
            self.screen("❌⭕ Choose your symbol")
            self.row([(s, lambda s=s: self.ttt_board(level, s)) for s in "XO"])

        self.difficulty("❌⭕ Tic Tac Toe", choose)

    def ttt_board(self, level, me):
        self.screen("❌⭕ Tic Tac Toe")
        ai, board, cells = "O" if me == "X" else "X", [" "] * 9, []
        info = self.label(f"You are {me}", 18)
        grid = tk.Frame(self.frame, bg="#6B6F99")
        grid.pack(pady=10)
        turn = [me == "X"]

        def place(i, symbol):
            board[i] = symbol
            cells[i].config(text=symbol, fg=PINK if symbol == "X" else BLUE)
            winner = ttt.check_winner(board)
            if winner:
                turn[0] = False
                result = "draw" if winner == "draw" else "win" if winner == me else "loss"
                frame = self.frame
                self.after(1200, lambda: frame.winfo_exists() and self.finish(result))
            return winner

        def computer():
            if grid.winfo_exists():
                if not place(ttt.get_ai_move(board, level, ai, me), ai):
                    turn[0] = True

        def click(i):
            if turn[0] and board[i] == " ":
                turn[0] = False
                if not place(i, me):
                    self.after(500, computer)

        for i in range(9):
            b = tk.Label(grid, width=4, height=2, font=font(30), bg=PANEL, cursor="hand2")
            b.grid(row=i // 3, column=i % 3, padx=4, pady=4)
            b.bind("<Button-1>", lambda e, i=i: click(i))
            cells.append(b)
        if me == "O":
            self.after(500, computer)

    # ---------- Number Guessing ----------
    def numbers(self):
        self.difficulty("🔢 Number Guessing", self.numbers_play)

    def numbers_play(self, level):
        high, tries = {"easy": (10, 5), "medium": (50, 7), "hard": (100, 8)}[level]
        secret, state = random.randint(1, high), {"tries": tries, "hints": 2, "last": None}
        self.screen("🔢 Number Guessing")
        self.label(f"Guess a number from 1 to {high} 🤔", 20)
        box = self.entry()
        msg = self.label(f"Tries left: {tries}", 18)

        def guess():
            text = box.get().strip()
            if not (text.isdecimal() and 1 <= int(text) <= high):
                return msg.config(text=f"Enter a number from 1 to {high}")
            n = state["last"] = int(text)
            box.delete(0, "end")
            state["tries"] -= 1
            if n == secret:
                return self.finish("win", f"The number was {secret}")
            if not state["tries"]:
                return self.finish("loss", f"The number was {secret}")
            close = abs(n - secret) <= max(1, (high - 1) // 10)
            msg.config(text=f"{'⬆ Too low' if n < secret else '⬇ Too high'}! "
                            f"{'🔥 Very close' if close else '❄ Far away'}\n"
                            f"Tries left: {state['tries']}")

        def hint():
            if not state["hints"]:
                msg.config(text="No hints left 🙊")
            elif state["last"] is None:
                msg.config(text="Guess first!")
            else:
                state["hints"] -= 1
                word = "bigger" if secret > state["last"] else "smaller"
                msg.config(text=f"💡 It is {word} than {state['last']}")

        box.bind("<Return>", lambda e: guess())
        self.row([("🎯 Guess", guess), ("💡 Hint", hint)])

    # ---------- Hangman ----------
    def hangman(self):
        def start(level):
            self.hangman_round(level, random.sample(hm.WORDS[level], hm.ROUNDS), 0, 0, 0)

        self.difficulty("🔤 Hangman", start)

    def hangman_round(self, level, words, index, won, total):
        if index == len(words):
            result = "win" if won >= 2 else "draw" if won == 1 else "loss"
            return self.finish(result, f"Words: {won}/{len(words)}   Points: {total}")
        data, settings = words[index], hm.DIFFICULTY_SETTINGS[level]
        secret, guessed, wrong = data["word"], {data["hint"]}, set()
        s = {"tries": settings["attempts"], "hints": settings["hints"],
             "points": hm.STARTING_SCORE}
        self.screen(f"🔤 Word {index + 1} of {len(words)}")
        self.label(f"Category: {data['category']}", 16)
        word, info = self.label(size=34, color=PURPLE), self.label()

        def update():
            word.config(text=hm.word_display(secret, guessed))
            info.config(text=f"{'❤️' * s['tries']}   Points: {s['points']}   "
                             f"Hints: {s['hints']}\nWrong: {', '.join(sorted(wrong))}")
            solved = hm.is_solved(secret, guessed)
            if solved or not s["tries"]:
                points = s["points"] if solved else 0
                self.screen("🎉 Great!" if solved else "😢 Oh no!")
                self.label(f"The word was {secret}\nYou earned {points} points", 22)
                self.button("Next ▶", lambda: self.hangman_round(
                    level, words, index + 1, won + solved, total + points)).pack()

        def miss(item):
            wrong.add(item)
            s["tries"] -= 1
            s["points"] = max(0, s["points"] - 1)

        def guess():
            text = box.get().strip().upper()
            box.delete(0, "end")
            if not text.isalpha() or text in wrong or (len(text) == 1 and text in guessed):
                return
            if text == secret or (len(text) == 1 and text in secret):
                guessed.update(text)
            else:
                miss(text)
            update()

        def hint():
            if s["hints"]:
                s["hints"] -= 1
                s["points"] = max(0, s["points"] - 2)
                guessed.add(random.choice([c for c in secret if c not in guessed]))
                update()

        def give_up():
            s["tries"] = 0
            update()

        box = self.entry("Type a letter or the full word")
        box.bind("<Return>", lambda e: guess())
        box.focus()
        self.row([("🎯 Guess", guess), ("💡 Hint", hint), ("🏳 Give up", give_up)])
        update()

    # ---------- Rock Paper Scissors ----------
    def rock(self):
        self.difficulty("✂️ Rock Paper Scissors", self.rock_play)

    def rock_play(self, level):
        rounds, target = rps.DIFFICULTY_SETTINGS[level]
        s = {"me": 0, "pc": 0, "n": 0}
        icons = {"Rock": "🪨", "Paper": "📄", "Scissors": "✂️"}
        self.screen("✂️ Rock Paper Scissors")
        self.label(f"First to {target} wins ({rounds} rounds max)", 16)
        show = self.label("❔  VS  ❔", 44)
        msg = self.label("Choose!", 18)

        def pick(choice):
            if s["n"] >= rounds or target in (s["me"], s["pc"]):
                return
            pc = rps.get_computer_choice()
            res = rps.get_round_result(choice, pc)
            s["n"] += 1
            s["me"] += res == "win"
            s["pc"] += res == "loss"
            show.config(text=f"{icons[choice]}  VS  {icons[pc]}")
            msg.config(text=f"{res.upper()}!   You {s['me']} - {s['pc']} Computer")
            if s["n"] >= rounds or target in (s["me"], s["pc"]):
                final = "win" if s["me"] > s["pc"] else "loss" if s["pc"] > s["me"] else "draw"
                frame = self.frame
                self.after(1500, lambda: frame.winfo_exists() and self.finish(
                    final, f"You {s['me']} - {s['pc']} Computer"))

        self.row([(f"{icons[c]} {c}", lambda c=c: pick(c)) for c in rps.li])

    # ---------- Guess the Animal ----------
    def animals(self):
        def start(level):
            chosen = random.sample(ANIMALS[level], ga.ANIMALS_PER_GAME)
            self.animal_round(level, chosen, 0, 0, 0)

        self.difficulty("🐾 Guess the Animal", start)

    def animal_round(self, level, chosen, index, won, total):
        if index == len(chosen):
            result = "win" if won >= 3 else "draw" if won == 2 else "loss"
            return self.finish(result, f"Animals: {won}/{len(chosen)}   Points: {total}")
        a, settings = chosen[index], ga.DIFFICULTY_SETTINGS[level]
        s = {"tries": settings["attempts"], "clue": 1, "hint": 0, "points": ga.STARTING_SCORE}
        self.screen(f"🐾 Animal {index + 1} of {len(chosen)}")
        info = self.label(color=PURPLE)
        text = self.label("🔎 " + a["clues"][0], 15)
        msg = self.label(color=RED)

        def update():
            info.config(text=f"{'❤️' * s['tries']}   Points: {s['points']}")

        def reveal(line, cost):
            text.config(text=text.cget("text") + "\n" + line)
            s["points"] = max(0, s["points"] - cost)
            update()

        def clue():
            if s["clue"] < settings["clues"]:
                reveal("🔎 " + a["clues"][s["clue"]], 1)
                s["clue"] += 1

        def hint():
            if s["hint"] < settings["hints"]:
                reveal("💡 " + a["hints"][s["hint"]], 2)
                s["hint"] += 1

        def end(solved):
            points = s["points"] if solved else 0
            self.screen("🎉 Correct!" if solved else "😢 Out of tries")
            self.label(f"It was: {a['name']}\nYou earned {points} points", 22)
            self.button("Next ▶", lambda: self.animal_round(
                level, chosen, index + 1, won + solved, total + points)).pack()

        def guess():
            answer = box.get().strip()
            if not answer:
                return
            if ga.is_correct_guess(answer, a):
                return end(True)
            box.delete(0, "end")
            s["tries"] -= 1
            s["points"] = max(0, s["points"] - 2)
            msg.config(text="Wrong guess! 🙈")
            update()
            if not s["tries"]:
                end(False)

        box = self.entry("Your guess")
        box.bind("<Return>", lambda e: guess())
        self.row([("🎯 Guess", guess), ("🔎 Clue", clue), ("💡 Hint", hint)])
        update()

    # ---------- Escape Room ----------
    def escape(self):
        def start(level):
            self.room(er.get_rooms_by_difficulty(level), {"i": 0, "lives": 3, "hints": 2})

        self.difficulty("🗝️ Escape Room", start)

    def room(self, rooms, s):
        if s["i"] == len(rooms):
            return self.finish("win", "You escaped! 🚪✨")
        if not s["lives"]:
            return self.finish("loss", "Trapped inside! 👻")
        r = rooms[s["i"]]
        self.screen(f"🗝️ {r['name']}")
        self.label(f"{'❤️' * s['lives']}   Hints: {s['hints']}", 16)
        self.label(r["story"])
        self.label(r["question"], 19, PURPLE)
        msg = self.label(color=ORANGE)

        def answer(value):
            if str(value).strip() == str(r["answer"]):
                s["i"] += 1
            else:
                s["lives"] -= 1
            self.room(rooms, s)

        def hint():
            if s["hints"] and not msg.cget("text"):
                s["hints"] -= 1
                msg.config(text="💡 " + r["hint"])

        if r["type"] == "choice":
            self.row([(o, lambda o=o: answer(o)) for o in r["options"]], 11)
        else:
            box = self.entry("Type a number")

            def submit():
                if box.get().strip().isdecimal():
                    answer(int(box.get()))

            box.bind("<Return>", lambda e: submit())
            self.row([("🔓 Unlock", submit)])
        self.button("💡 Hint", hint, TEAL).pack(pady=5)


if __name__ == "__main__":
    App().mainloop()