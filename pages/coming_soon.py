import customtkinter as ctk

from gui.themes import AppTheme


class ComingSoonPage(ctk.CTkFrame):
    """A consistent, polished preview for modules that are on the roadmap."""

    def __init__(self, parent, icon, title, description, features, release):
        super().__init__(parent, fg_color=AppTheme.BACKGROUND)
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=2)
        self.grid_rowconfigure(1, weight=1)

        ctk.CTkLabel(self, text="IN DEVELOPMENT", text_color=AppTheme.ACCENT, font=(AppTheme.FONT, 11, "bold")).grid(
            row=0, column=0, columnspan=2, padx=42, pady=(44, 7), sticky="w"
        )
        ctk.CTkLabel(self, text=f"{icon}  {title}", text_color=AppTheme.TEXT, font=AppTheme.TITLE_FONT).grid(
            row=0, column=0, columnspan=2, padx=42, pady=(64, 0), sticky="w"
        )

        main_card = ctk.CTkFrame(self, corner_radius=20, fg_color=AppTheme.SURFACE, border_width=1, border_color=AppTheme.BORDER)
        main_card.grid(row=1, column=0, padx=(42, 12), pady=(28, 42), sticky="nsew")
        ctk.CTkLabel(main_card, text="COMING SOON", text_color=AppTheme.PRIMARY_HOVER, fg_color="#2B2454", corner_radius=10,
                     font=(AppTheme.FONT, 11, "bold"), padx=11, pady=6).pack(anchor="w", padx=28, pady=(28, 16))
        ctk.CTkLabel(main_card, text=description, text_color=AppTheme.TEXT, justify="left", wraplength=500,
                     font=(AppTheme.FONT, 18, "bold")).pack(anchor="w", padx=28)
        ctk.CTkLabel(main_card, text="We’re crafting a more playful, more polished experience for this module.",
                     text_color=AppTheme.MUTED, justify="left", wraplength=500, font=AppTheme.BODY_FONT).pack(anchor="w", padx=28, pady=(12, 24))
        ctk.CTkLabel(main_card, text="PLANNED HIGHLIGHTS", text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 10, "bold")).pack(
            anchor="w", padx=28, pady=(4, 8)
        )
        for feature in features:
            ctk.CTkLabel(main_card, text=f"✓   {feature}", text_color=AppTheme.MUTED, font=AppTheme.BODY_FONT).pack(
                anchor="w", padx=28, pady=3
            )

        side_card = ctk.CTkFrame(self, corner_radius=20, fg_color=AppTheme.SURFACE_ALT)
        side_card.grid(row=1, column=1, padx=(12, 42), pady=(28, 42), sticky="nsew")
        ctk.CTkLabel(side_card, text=icon, text_color=AppTheme.ACCENT, font=(AppTheme.FONT, 54, "bold")).pack(pady=(42, 14))
        ctk.CTkLabel(side_card, text="ON THE ROADMAP", text_color=AppTheme.SUBTLE, font=(AppTheme.FONT, 10, "bold")).pack()
        ctk.CTkLabel(side_card, text=release, text_color=AppTheme.TEXT, font=(AppTheme.FONT, 25, "bold")).pack(pady=(4, 26))
        ctk.CTkFrame(side_card, height=1, fg_color=AppTheme.BORDER).pack(fill="x", padx=28, pady=(0, 22))
        ctk.CTkLabel(side_card, text="Stay curious", text_color=AppTheme.TEXT, font=(AppTheme.FONT, 16, "bold")).pack()
        ctk.CTkLabel(side_card, text="New games are being\nassembled in the studio.", text_color=AppTheme.MUTED,
                     justify="center", font=AppTheme.BODY_FONT).pack(pady=(6, 16))
