# ==========================================================
# Snakes & Ladders Page
# ==========================================================

import random

import customtkinter as ctk

from gui.themes import AppTheme


class SnakesLaddersPage(ctk.CTkFrame):
    """A two-player Snakes & Ladders board."""

    SNAKES = {99: 80, 95: 75, 92: 88, 74: 53, 64: 60, 62: 19, 46: 25, 16: 6}
    LADDERS = {4: 14, 9: 31, 20: 38, 28: 84, 40: 59, 51: 67, 63: 81, 71: 91}
    PLAYER_TOKENS = ("🔴", "🔵")
    PLAYER_NAMES = ("Player 1", "Player 2")

    def __init__(self, parent):
        super().__init__(parent, fg_color=AppTheme.BACKGROUND)

        self.positions = [0, 0]
        self.current_player = 0
        self.game_over = False
        self.square_labels = {}

        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=3)
        self.grid_rowconfigure(0, weight=1)

        self.create_controls()
        self.create_board()
        self.update_game_view()

    def create_controls(self):
        controls = ctk.CTkFrame(self, width=290, corner_radius=20, fg_color=AppTheme.SURFACE)
        controls.grid(row=0, column=0, padx=20, pady=20, sticky="ns")
        controls.grid_propagate(False)

        ctk.CTkLabel(
            controls,
            text="SNAKES &\nLADDERS",
            text_color=AppTheme.TEXT,
            font=(AppTheme.FONT, 25, "bold"),
            wraplength=230,
        ).pack(padx=15, pady=(24, 12))

        self.turn_label = ctk.CTkLabel(
            controls,
            text_color=AppTheme.ACCENT,
            font=(AppTheme.FONT, 17, "bold"),
            wraplength=230,
        )
        self.turn_label.pack(padx=15, pady=(10, 5))

        self.dice_label = ctk.CTkLabel(
            controls,
            text="🎲 —",
            text_color=AppTheme.TEXT,
            font=(AppTheme.FONT, 36, "bold"),
        )
        self.dice_label.pack(pady=(8, 5))

        self.roll_button = ctk.CTkButton(
            controls,
            text="🎲 Roll Dice",
            height=45, corner_radius=12, fg_color=AppTheme.PRIMARY, hover_color=AppTheme.PRIMARY_HOVER,
            command=self.roll_dice,
        )
        self.roll_button.pack(fill="x", padx=20, pady=(10, 8))

        ctk.CTkButton(
            controls,
            text="🔄 New Game",
            height=42,
            corner_radius=12, fg_color=AppTheme.SURFACE_ALT,
            hover_color=AppTheme.SURFACE_HOVER,
            command=self.new_game,
        ).pack(fill="x", padx=20, pady=8)

        self.position_label = ctk.CTkLabel(
            controls,
            justify="left",
            text_color=AppTheme.MUTED, font=(AppTheme.FONT, 14),
        )
        self.position_label.pack(padx=20, pady=(20, 12), anchor="w")

        rules = ctk.CTkLabel(
            controls,
            text="How to play\nRoll the dice and race to square 100.\n🪜 climb ladders • 🐍 slide down snakes",
            justify="left",
            wraplength=230,
            font=(AppTheme.FONT, 12),
            text_color=AppTheme.SUBTLE,
        )
        rules.pack(padx=20, pady=(8, 20), anchor="w")

    def create_board(self):
        board_frame = ctk.CTkFrame(self, corner_radius=20, fg_color=AppTheme.SURFACE, border_width=1, border_color=AppTheme.BORDER)
        board_frame.grid(row=0, column=1, padx=(0, 20), pady=20, sticky="nsew")

        for index in range(10):
            board_frame.grid_columnconfigure(index, weight=1, uniform="board")
            board_frame.grid_rowconfigure(index, weight=1, uniform="board")

        for square in range(1, 101):
            row, column = self.square_coordinates(square)
            label = ctk.CTkLabel(
                board_frame,
                text=str(square),
                corner_radius=8,
                font=(AppTheme.FONT, 12, "bold"),
                justify="center",
            )
            label.grid(row=row, column=column, padx=2, pady=2, sticky="nsew")
            self.square_labels[square] = label

    @staticmethod
    def square_coordinates(square):
        """Map a board square to a bottom-to-top serpentine grid position."""
        row_from_bottom = (square - 1) // 10
        position_in_row = (square - 1) % 10
        column = position_in_row if row_from_bottom % 2 == 0 else 9 - position_in_row
        return 9 - row_from_bottom, column

    def roll_dice(self):
        if self.game_over:
            return

        roll = random.randint(1, 6)
        player = self.current_player
        old_position = self.positions[player]
        target = old_position + roll
        message = f"{self.PLAYER_NAMES[player]} rolled {roll}."

        if target <= 100:
            self.positions[player] = target
            if target in self.LADDERS:
                self.positions[player] = self.LADDERS[target]
                message += f" Climbed a ladder to {self.positions[player]}!"
            elif target in self.SNAKES:
                self.positions[player] = self.SNAKES[target]
                message += f" Slid down a snake to {self.positions[player]}."
        else:
            message += " Need an exact roll to reach 100."

        self.dice_label.configure(text=f"🎲 {roll}")
        if self.positions[player] == 100:
            self.game_over = True
            self.roll_button.configure(state="disabled")
            message = f"🏆 {self.PLAYER_NAMES[player]} wins!"
        else:
            self.current_player = 1 - self.current_player

        self.update_game_view(message)

    def new_game(self):
        self.positions = [0, 0]
        self.current_player = 0
        self.game_over = False
        self.dice_label.configure(text="🎲 —")
        self.roll_button.configure(state="normal")
        self.update_game_view("New game — Player 1 goes first.")

    def update_game_view(self, message=None):
        for square, label in self.square_labels.items():
            tokens = "".join(
                self.PLAYER_TOKENS[index]
                for index, position in enumerate(self.positions)
                if position == square
            )
            if square in self.LADDERS:
                color = "#174E4C"
                marker = "🪜"
            elif square in self.SNAKES:
                color = "#593044"
                marker = "🐍"
            else:
                color = AppTheme.SURFACE_ALT if square % 2 else "#202B47"
                marker = ""
            label.configure(text=f"{square} {marker}\n{tokens}", fg_color=color)

        if self.game_over:
            turn_text = "Game over"
        else:
            turn_text = f"{self.PLAYER_TOKENS[self.current_player]} {self.PLAYER_NAMES[self.current_player]}'s turn"
        self.turn_label.configure(text=turn_text)
        positions = "\n".join(
            f"{token} {name}: {position or 'Start'}"
            for token, name, position in zip(self.PLAYER_TOKENS, self.PLAYER_NAMES, self.positions)
        )
        if message:
            positions += f"\n\n{message}"
        self.position_label.configure(text=positions)
