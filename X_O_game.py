import tkinter as tk
from tkinter import messagebox
import random

class XOGame:
    def __init__(self, root):
        self.root = root
        self.root.title("XO Game (Tic Tac Toe)")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")

        self.current_player = "X"
        self.board = [" " for _ in range(9)]
        self.game_over = False

        self.create_widgets()

    def create_widgets(self):
        self.title_label = tk.Label(
            self.root,
            text="XO Game (Tic Tac Toe)",
            font=("Arial", 20, "bold"),
            fg="#2c3e50",
            bg="#f0f0f0"
        )
        self.title_label.pack(pady=10)

        self.board_frame = tk.Frame(self.root, bg="#f0f0f0")
        self.board_frame.pack()

        self.buttons = []   # ✅ name fixed

        for i in range(9):
            btn = tk.Button(
                self.board_frame,
                text=" ",
                font=("Arial", 20, "bold"),
                width=5,
                height=2,
                bg="#ecf0f1",
                fg="#2c3e50",
                command=lambda idx=i: self.make_move(idx)
            )
            btn.grid(row=i//3, column=i%3, padx=5, pady=5)
            self.buttons.append(btn)

        self.reset_button = tk.Button(
            self.root,
            text="Play Again",
            font=("Arial", 14),
            bg="#3498db",
            fg="white",
            command=self.reset_game   # ✅ fixed
        )
        self.reset_button.pack(pady=20)

        self.player_label = tk.Label(
            self.root,
            text=f"Current Player: {self.current_player}",
            font=("Arial", 14),
            fg="#e74c3c",
            bg="#f0f0f0"
        )
        self.player_label.pack()

    def make_move(self, position):
        if not self.game_over and self.board[position] == " ":
            self.board[position] = self.current_player
            self.buttons[position].config(
                text=self.current_player,
                fg="#e74c3c" if self.current_player == "X" else "#3498db"
            )

            if self.check_win():
                self.game_over = True
                messagebox.showinfo("Game Over", f"Player {self.current_player} wins!")
            elif self.check_draw():
                self.game_over = True
                messagebox.showinfo("Game Over", "It's a draw!")
            else:
                self.current_player = "O" if self.current_player == "X" else "X"
                self.player_label.config(
                    text=f"Current Player: {self.current_player}"
                )

                if self.current_player == "O":
                    self.root.after(500, self.computer_move)

    def computer_move(self):
        empty = [i for i, v in enumerate(self.board) if v == " "]
        if empty:
            self.make_move(random.choice(empty))

    def check_win(self):
        wins = [
            [0,1,2],[3,4,5],[6,7,8],
            [0,3,6],[1,4,7],[2,5,8],
            [0,4,8],[2,4,6]
        ]

        for combo in wins:
            if self.board[combo[0]] == self.board[combo[1]] == self.board[combo[2]] != " ":
                self.highlight_winning_cells(combo)
                return True
        return False

    def highlight_winning_cells(self, cells):
        for c in cells:
            self.buttons[c].config(bg="#2ecc71", fg="white")

    def check_draw(self):
        return " " not in self.board

    def reset_game(self):   # ✅ fixed name
        self.current_player = "X"
        self.board = [" " for _ in range(9)]
        self.game_over = False
        self.player_label.config(text=f"Current Player: {self.current_player}")

        for btn in self.buttons:
            btn.config(text=" ", bg="#ecf0f1", fg="#2c3e50")

if __name__ == "__main__":
    root = tk.Tk()
    XOGame(root)
    root.mainloop()
