import customtkinter as ctk

from gui.themes import AppTheme


class HomePage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, fg_color=AppTheme.BACKGROUND)
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(2, weight=1)
        self.create_content()

    def create_content(self):
        hero = ctk.CTkFrame(self, fg_color="transparent")
        hero.grid(row=0, column=0, columnspan=2, padx=38, pady=(38, 18), sticky="ew")
        ctk.CTkLabel(hero, text="GAME NIGHT,\nMADE SIMPLE.", justify="left", text_color=AppTheme.TEXT,
                     font=(AppTheme.FONT, 34, "bold")).pack(anchor="w")
        ctk.CTkLabel(hero, text="Pick a game, invite a challenger, and let the fun begin.", text_color=AppTheme.MUTED,
                     font=(AppTheme.FONT, 16)).pack(anchor="w", pady=(8, 0))

        play_card = ctk.CTkFrame(self, corner_radius=20, fg_color=AppTheme.PRIMARY)
        play_card.grid(row=1, column=0, padx=(38, 10), pady=10, sticky="nsew")
        ctk.CTkLabel(play_card, text="PLAY NOW", text_color="#DCD5FF", font=(AppTheme.FONT, 11, "bold")).pack(
            anchor="w", padx=26, pady=(24, 6)
        )
        ctk.CTkLabel(play_card, text="🐍  Snakes & Ladders", text_color=AppTheme.TEXT, font=(AppTheme.FONT, 25, "bold")).pack(
            anchor="w", padx=26
        )
        ctk.CTkLabel(play_card, text="A classic two-player race with a little luck\nand plenty of surprises.",
                     text_color="#E8E4FF", justify="left", font=AppTheme.BODY_FONT).pack(anchor="w", padx=26, pady=(8, 18))
        self.play_button = ctk.CTkButton(play_card, text="Start a game  →", width=155, height=40, corner_radius=11,
                                          fg_color=AppTheme.TEXT, hover_color="#E2E6F7", text_color=AppTheme.PRIMARY,
                                          font=AppTheme.BUTTON_FONT)
        self.play_button.pack(anchor="w", padx=26, pady=(0, 24))

        stats = ctk.CTkFrame(self, corner_radius=20, fg_color=AppTheme.SURFACE)
        stats.grid(row=1, column=1, padx=(10, 38), pady=10, sticky="nsew")
        ctk.CTkLabel(stats, text="YOUR LOUNGE", text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 11, "bold")).pack(
            anchor="w", padx=24, pady=(22, 12)
        )
        metrics = ctk.CTkFrame(stats, fg_color="transparent")
        metrics.pack(fill="x", padx=24, pady=(0, 20))
        for column in range(3):
            metrics.grid_columnconfigure(column, weight=1)
        for column, (number, label) in enumerate((("01", "LIVE GAME"), ("04", "UP NEXT"), ("∞", "FUN"))):
            ctk.CTkLabel(metrics, text=number, text_color=AppTheme.ACCENT, font=(AppTheme.FONT, 25, "bold")).grid(row=0, column=column)
            ctk.CTkLabel(metrics, text=label, text_color=AppTheme.MUTED, font=(AppTheme.FONT, 9, "bold")).grid(row=1, column=column, pady=(2, 0))

        section = ctk.CTkFrame(self, fg_color="transparent")
        section.grid(row=2, column=0, columnspan=2, padx=38, pady=(22, 34), sticky="nsew")
        section.grid_columnconfigure((0, 1), weight=1)
        ctk.CTkLabel(section, text="Explore the collection", text_color=AppTheme.TEXT, font=AppTheme.HEADING_FONT).grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 14)
        )
        cards = (("⌕", "Word Search", "Find hidden words", "V2"), ("#", "Number Puzzle", "Slide, solve, repeat", "V3"),
                 ("⌘", "Maze", "Find the way out", "V4"), ("▦", "Crossword", "Clues meet creativity", "V5"))
        for index, (icon, title, detail, release) in enumerate(cards):
            row, column = divmod(index, 2)
            card = ctk.CTkFrame(section, corner_radius=16, fg_color=AppTheme.SURFACE, border_width=1, border_color=AppTheme.BORDER)
            card.grid(row=row + 1, column=column, padx=(0, 12) if column == 0 else (12, 0), pady=8, sticky="ew")
            ctk.CTkLabel(card, text=icon, text_color=AppTheme.ACCENT, font=(AppTheme.FONT, 22, "bold")).grid(row=0, column=0, rowspan=2, padx=18, pady=16)
            ctk.CTkLabel(card, text=title, text_color=AppTheme.TEXT, font=(AppTheme.FONT, 15, "bold")).grid(row=0, column=1, sticky="sw", pady=(15, 0))
            ctk.CTkLabel(card, text=detail, text_color=AppTheme.MUTED, font=AppTheme.SMALL_FONT).grid(row=1, column=1, sticky="nw", pady=(2, 15))
            ctk.CTkLabel(card, text=release, text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 10, "bold")).grid(row=0, column=2, rowspan=2, padx=16)
