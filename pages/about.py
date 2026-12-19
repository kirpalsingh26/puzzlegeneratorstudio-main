import customtkinter as ctk

from gui.themes import AppTheme


class AboutPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color=AppTheme.BACKGROUND)
        self.grid_columnconfigure((0, 1), weight=1)
        self.create_widgets()

    def create_widgets(self):
        ctk.CTkLabel(self, text="ABOUT THE STUDIO", text_color=AppTheme.ACCENT, font=(AppTheme.FONT, 11, "bold")).grid(
            row=0, column=0, columnspan=2, padx=42, pady=(44, 7), sticky="w"
        )
        ctk.CTkLabel(self, text="Made for small moments\nof big fun.", text_color=AppTheme.TEXT, justify="left", font=(AppTheme.FONT, 32, "bold")).grid(
            row=0, column=0, columnspan=2, padx=42, pady=(68, 24), sticky="w"
        )
        story = ctk.CTkFrame(self, corner_radius=20, fg_color=AppTheme.SURFACE, border_width=1, border_color=AppTheme.BORDER)
        story.grid(row=1, column=0, padx=(42, 12), pady=10, sticky="nsew")
        ctk.CTkLabel(story, text="Puzzle Studio", text_color=AppTheme.TEXT, font=AppTheme.HEADING_FONT).pack(anchor="w", padx=28, pady=(28, 12))
        ctk.CTkLabel(story, text="A modern desktop lounge for the timeless joy of puzzles.\n\nStart with a game of Snakes & Ladders today, then watch the collection grow with Word Search, Number Puzzle, Maze, and Crossword.",
                     text_color=AppTheme.MUTED, justify="left", wraplength=520, font=(AppTheme.FONT, 15)).pack(anchor="w", padx=28, pady=(0, 28))
        tech = ctk.CTkFrame(self, corner_radius=20, fg_color=AppTheme.SURFACE_ALT)
        tech.grid(row=1, column=1, padx=(12, 42), pady=10, sticky="nsew")
        ctk.CTkLabel(tech, text="BUILT WITH", text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 10, "bold")).pack(anchor="w", padx=28, pady=(28, 14))
        for name, detail in (("Python", "Game logic"), ("CustomTkinter", "Native desktop UI"), ("Modular design", "Ready to grow")):
            row = ctk.CTkFrame(tech, fg_color="transparent")
            row.pack(fill="x", padx=28, pady=8)
            ctk.CTkLabel(row, text="✦", text_color=AppTheme.ACCENT, font=(AppTheme.FONT, 16, "bold")).pack(side="left")
            ctk.CTkLabel(row, text=name, text_color=AppTheme.TEXT, font=(AppTheme.FONT, 14, "bold")).pack(side="left", padx=10)
            ctk.CTkLabel(row, text=detail, text_color=AppTheme.MUTED, font=AppTheme.SMALL_FONT).pack(side="right")
        ctk.CTkLabel(self, text="PUZZLE STUDIO  /  VERSION 1.0", text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 10, "bold")).grid(
            row=2, column=0, columnspan=2, padx=42, pady=(20, 36), sticky="w"
        )
