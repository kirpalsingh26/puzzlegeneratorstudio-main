import customtkinter as ctk

from gui.themes import AppTheme


class Sidebar(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, width=250, corner_radius=0, fg_color=AppTheme.SURFACE)
        self.grid_propagate(False)
        self.nav_buttons = {}

        ctk.CTkLabel(self, text="MENU", text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 11, "bold")).pack(
            anchor="w", padx=24, pady=(28, 10)
        )
        self.home_button = self.create_button("home", "⌂", "Home")
        self.snakes_ladders_button = self.create_button("snakes_ladders", "♟", "Snakes & Ladders")

        ctk.CTkLabel(self, text="EXPLORE", text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 11, "bold")).pack(
            anchor="w", padx=24, pady=(26, 10)
        )
        self.word_search_button = self.create_button("word_search", "⌕", "Word Search")
        self.number_puzzle_button = self.create_button("number_puzzle", "#", "Number Puzzle")
        self.maze_button = self.create_button("maze", "⌘", "Maze")
        self.crossword_button = self.create_button("crossword", "▦", "Crossword")

        ctk.CTkFrame(self, height=1, fg_color=AppTheme.BORDER).pack(fill="x", padx=20, pady=(24, 16))
        self.about_button = self.create_button("about", "i", "About Studio")

        ctk.CTkFrame(self, fg_color="transparent").pack(expand=True, fill="both")
        ctk.CTkLabel(self, text="PUZZLE STUDIO  •  V1.0", text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 10, "bold")).pack(pady=(0, 10))
        self.exit_button = ctk.CTkButton(
            self, text="Exit application", height=38, corner_radius=10, fg_color="transparent",
            border_width=1, border_color=AppTheme.BORDER, hover_color="#30213B", text_color=AppTheme.MUTED,
            font=AppTheme.BODY_FONT, command=parent.destroy
        )
        self.exit_button.pack(fill="x", padx=20, pady=(0, 22))

    def create_button(self, route, icon, label):
        button = ctk.CTkButton(
            self, text=f"{icon}    {label}", height=44, anchor="w", corner_radius=10,
            fg_color="transparent", hover_color=AppTheme.SURFACE_HOVER, text_color=AppTheme.MUTED,
            font=AppTheme.BODY_FONT
        )
        button.pack(fill="x", padx=14, pady=3)
        self.nav_buttons[route] = button
        return button

    def set_active(self, route):
        for name, button in self.nav_buttons.items():
            active = name == route
            button.configure(
                fg_color=AppTheme.PRIMARY if active else "transparent",
                hover_color=AppTheme.PRIMARY_HOVER if active else AppTheme.SURFACE_HOVER,
                text_color=AppTheme.TEXT if active else AppTheme.MUTED,
            )
