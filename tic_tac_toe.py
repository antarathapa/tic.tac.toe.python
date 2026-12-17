"""
Tic-Tac-Toe — a small desktop game built with Python and Tkinter.

Run with: python tic_tac_toe.py
Only Python's standard library is required.
"""

import random
import tkinter as tk
from tkinter import ttk


HUMAN = "X"
COMPUTER = "O"
EMPTY = ""
WIN_LINES = (
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
)


def winner(board):
    """Return X or O if either player has won, otherwise None."""
    for a, b, c in WIN_LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None


def available_moves(board):
    return [i for i, mark in enumerate(board) if not mark]


def minimax(board, is_maximizing):
    """Return the best possible score for the current board."""
    result = winner(board)
    if result == COMPUTER:
        return 1
    if result == HUMAN:
        return -1
    if not available_moves(board):
        return 0

    scores = []
    for move in available_moves(board):
        board[move] = COMPUTER if is_maximizing else HUMAN
        scores.append(minimax(board, not is_maximizing))
        board[move] = EMPTY
    return max(scores) if is_maximizing else min(scores)


def choose_computer_move(board, difficulty):
    moves = available_moves(board)
    if not moves:
        return None

    if difficulty == "Easy":
        return random.choice(moves)

    # Medium: take a win, block an immediate loss, otherwise play randomly.
    if difficulty == "Medium":
        for mark in (COMPUTER, HUMAN):
            for move in moves:
                board[move] = mark
                is_winning = winner(board) == mark
                board[move] = EMPTY
                if is_winning:
                    return move
        return random.choice(moves)

    # Hard: minimax plays optimally. Randomize equally good moves.
    best_score = float("-inf")
    best_moves = []
    for move in moves:
        board[move] = COMPUTER
        score = minimax(board, False)
        board[move] = EMPTY
        if score > best_score:
            best_score = score
            best_moves = [move]
        elif score == best_score:
            best_moves.append(move)
    return random.choice(best_moves)


class TicTacToeApp:
    BG = "#101827"
    PANEL = "#1b2940"
    X_COLOR = "#60a5fa"
    O_COLOR = "#fbbf24"
    TEXT = "#f8fafc"
    MUTED = "#a8b4c7"
    ACCENT = "#7c9cff"

    def __init__(self, root):
        self.root = root
        self.root.title("Tic-Tac-Toe | Python")
        self.root.configure(bg=self.BG)
        self.root.resizable(False, False)

        self.board = [EMPTY] * 9
        self.current_player = HUMAN
        self.game_over = False
        self.scores = {HUMAN: 0, COMPUTER: 0, "Draw": 0}
        self.mode = tk.StringVar(value="Computer")
        self.difficulty = tk.StringVar(value="Hard")
        self.buttons = []

        self.build_ui()
        self.update_status("Your turn — you're X.")

    def build_ui(self):
        outer = tk.Frame(self.root, bg=self.BG, padx=22, pady=20)
        outer.pack()

        tk.Label(
            outer, text="TIC-TAC-TOE", font=("Segoe UI", 24, "bold"),
            bg=self.BG, fg=self.TEXT
        ).pack()
        tk.Label(
            outer, text="A classic game, built with Python",
            font=("Segoe UI", 10), bg=self.BG, fg=self.MUTED
        ).pack(pady=(2, 16))

        settings = tk.Frame(outer, bg=self.BG)
        settings.pack(fill="x", pady=(0, 12))

        tk.Label(settings, text="Opponent", bg=self.BG, fg=self.MUTED).grid(
            row=0, column=0, sticky="w", padx=(0, 8)
        )
        mode_box = ttk.Combobox(
            settings, textvariable=self.mode, values=("Computer", "2 Players"),
            state="readonly", width=11
        )
        mode_box.grid(row=0, column=1, padx=(0, 14))
        mode_box.bind("<<ComboboxSelected>>", lambda _event: self.new_round())

        tk.Label(settings, text="Difficulty", bg=self.BG, fg=self.MUTED).grid(
            row=0, column=2, sticky="w", padx=(0, 8)
        )
        self.level_box = ttk.Combobox(
            settings, textvariable=self.difficulty,
            values=("Easy", "Medium", "Hard"), state="readonly", width=9
        )
        self.level_box.grid(row=0, column=3)
        self.level_box.bind("<<ComboboxSelected>>", lambda _event: self.new_round())

        self.status = tk.Label(
            outer, text="", font=("Segoe UI", 11, "bold"),
            bg=self.PANEL, fg=self.TEXT, padx=12, pady=11, width=30
        )
        self.status.pack(fill="x", pady=(0, 12))

        board_frame = tk.Frame(outer, bg=self.BG)
        board_frame.pack()
        for index in range(9):
            button = tk.Button(
                board_frame, text="", font=("Segoe UI", 30, "bold"),
                width=3, height=1, bg=self.PANEL, fg=self.TEXT,
                activebackground="#2b3c59", activeforeground=self.TEXT,
                relief="flat", bd=0, cursor="hand2",
                command=lambda i=index: self.play(i)
            )
            button.grid(
                row=index // 3, column=index % 3,
                padx=4, pady=4, ipadx=5, ipady=5
            )
            self.buttons.append(button)

        score_frame = tk.Frame(outer, bg=self.BG)
        score_frame.pack(fill="x", pady=(15, 12))
        self.score_labels = {}
        for column, (key, label) in enumerate(
            ((HUMAN, "X WINS"), ("Draw", "DRAWS"), (COMPUTER, "O WINS"))
        ):
            cell = tk.Frame(score_frame, bg=self.PANEL, padx=12, pady=8)
            cell.grid(row=0, column=column, padx=4, sticky="ew")
            score_frame.grid_columnconfigure(column, weight=1)
            tk.Label(cell, text=label, bg=self.PANEL, fg=self.MUTED,
                     font=("Segoe UI", 8, "bold")).pack()
            value = tk.Label(cell, text="0", bg=self.PANEL, fg=self.TEXT,
                             font=("Segoe UI", 16, "bold"))
            value.pack()
            self.score_labels[key] = value

        actions = tk.Frame(outer, bg=self.BG)
        actions.pack(fill="x")
        tk.Button(
            actions, text="New Round", command=self.new_round,
            bg=self.ACCENT, fg="#101827", activebackground="#9bb1ff",
            relief="flat", font=("Segoe UI", 10, "bold"),
            padx=15, pady=8, cursor="hand2"
        ).pack(side="left", expand=True, fill="x", padx=(0, 5))
        tk.Button(
            actions, text="Reset Scores", command=self.reset_scores,
            bg=self.PANEL, fg=self.TEXT, activebackground="#2b3c59",
            relief="flat", font=("Segoe UI", 10, "bold"),
            padx=15, pady=8, cursor="hand2"
        ).pack(side="left", expand=True, fill="x", padx=(5, 0))

        tk.Label(
            outer, text="Made with Python • Tkinter",
            bg=self.BG, fg=self.MUTED, font=("Segoe UI", 8)
        ).pack(pady=(14, 0))

    def update_status(self, message):
        self.status.config(text=message)

    def play(self, index):
        if self.game_over or self.board[index]:
            return

        self.make_move(index, self.current_player)
        if self.finish_if_needed():
            return

        if self.mode.get() == "Computer":
            self.current_player = COMPUTER
            self.update_status("Computer is thinking…")
            self.root.after(350, self.computer_turn)
        else:
            self.current_player = HUMAN if self.current_player == COMPUTER else COMPUTER
            self.update_status(f"Player {self.current_player}'s turn.")

    def computer_turn(self):
        if self.game_over:
            return
        move = choose_computer_move(self.board, self.difficulty.get())
        if move is not None:
            self.make_move(move, COMPUTER)
        if not self.finish_if_needed():
            self.current_player = HUMAN
            self.update_status("Your turn — you're X.")

    def make_move(self, index, mark):
        self.board[index] = mark
        color = self.X_COLOR if mark == HUMAN else self.O_COLOR
        self.buttons[index].config(
            text=mark, fg=color, disabledforeground=color, state="disabled"
        )

    def finish_if_needed(self):
        result = winner(self.board)
        if result:
            self.game_over = True
            self.scores[result] += 1
            self.score_labels[result].config(text=str(self.scores[result]))
            self.update_status(f"Player {result} wins! 🎉")
            self.highlight_winning_line()
            self.disable_board()
            return True
        if not available_moves(self.board):
            self.game_over = True
            self.scores["Draw"] += 1
            self.score_labels["Draw"].config(text=str(self.scores["Draw"]))
            self.update_status("It's a draw! Good game.")
            return True
        return False

    def highlight_winning_line(self):
        for line in WIN_LINES:
            a, b, c = line
            if self.board[a] and self.board[a] == self.board[b] == self.board[c]:
                for index in line:
                    self.buttons[index].config(bg="#285443")
                break

    def disable_board(self):
        for button in self.buttons:
            button.config(state="disabled")

    def new_round(self):
        self.board = [EMPTY] * 9
        self.current_player = HUMAN
        self.game_over = False
        self.level_box.config(
            state="readonly" if self.mode.get() == "Computer" else "disabled"
        )
        for button in self.buttons:
            button.config(text="", state="normal", bg=self.PANEL, fg=self.TEXT)
        self.update_status(
            "Your turn — you're X." if self.mode.get() == "Computer"
            else "Player X's turn."
        )

    def reset_scores(self):
        self.scores = {HUMAN: 0, COMPUTER: 0, "Draw": 0}
        for key, label in self.score_labels.items():
            label.config(text="0")
        self.new_round()


def main():
    root = tk.Tk()
    TicTacToeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
