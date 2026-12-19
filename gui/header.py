import customtkinter as ctk

from gui.themes import AppTheme


class Header(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent, height=88, corner_radius=0, fg_color=AppTheme.SURFACE)
        self.grid_propagate(False)
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)

        brand = ctk.CTkFrame(self, fg_color="transparent")
        brand.grid(row=0, column=0, padx=28, sticky="w")
        ctk.CTkLabel(brand, text="✦", text_color=AppTheme.ACCENT, font=(AppTheme.FONT, 30, "bold")).pack(side="left", padx=(0, 9))
        copy = ctk.CTkFrame(brand, fg_color="transparent")
        copy.pack(side="left")
        ctk.CTkLabel(copy, text="Puzzle Studio", text_color=AppTheme.TEXT, font=(AppTheme.FONT, 22, "bold")).pack(anchor="w")
        ctk.CTkLabel(copy, text="PLAY • DISCOVER • MASTER", text_color=AppTheme.MUTED, font=(AppTheme.FONT, 10, "bold")).pack(anchor="w")

        ctk.CTkLabel(
            self, text="Your game lounge", text_color=AppTheme.MUTED, font=AppTheme.BODY_FONT
        ).grid(row=0, column=1)

        badge = ctk.CTkLabel(
            self, text="●  ONLINE", text_color=AppTheme.ACCENT, fg_color=AppTheme.ACCENT_DARK,
            corner_radius=14, font=(AppTheme.FONT, 11, "bold"), padx=13, pady=7
        )
        badge.grid(row=0, column=2, padx=28, sticky="e")
