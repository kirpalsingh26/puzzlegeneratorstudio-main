from pages.coming_soon import ComingSoonPage


class CrosswordPage(ComingSoonPage):
    def __init__(self, parent):
        super().__init__(parent, "▦", "Crossword", "Thoughtful clues and elegant grids, designed for the little spark when an answer clicks.",
                         ["Across and down clues", "Hints and reveal tools", "Flexible difficulty and themes"], "VERSION 5.0")
