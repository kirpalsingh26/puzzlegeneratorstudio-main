import customtkinter as ctk


class AppTheme:
    """Shared visual tokens for the application."""

    APPEARANCE_MODE = "Dark"
    COLOR_THEME = "dark-blue"
    WINDOW_WIDTH = 1440
    WINDOW_HEIGHT = 860
    MIN_WIDTH = 1180
    MIN_HEIGHT = 720
    TITLE = "Puzzle Studio"

    BACKGROUND = "#0B1020"
    SURFACE = "#121A2E"
    SURFACE_ALT = "#19233D"
    SURFACE_HOVER = "#223053"
    BORDER = "#2A385B"
    PRIMARY = "#7C5CFC"
    PRIMARY_HOVER = "#947BFF"
    ACCENT = "#20D4B2"
    ACCENT_DARK = "#155E61"
    DANGER = "#F0526B"
    TEXT = "#F5F7FF"
    MUTED = "#94A3C7"
    SUBTLE = "#64749B"

    FONT = "Avenir Next"
    TITLE_FONT = (FONT, 30, "bold")
    HEADING_FONT = (FONT, 22, "bold")
    BODY_FONT = (FONT, 14)
    SMALL_FONT = (FONT, 12)
    BUTTON_FONT = (FONT, 14, "bold")


def load_theme():
    ctk.set_appearance_mode(AppTheme.APPEARANCE_MODE)
    ctk.set_default_color_theme(AppTheme.COLOR_THEME)
