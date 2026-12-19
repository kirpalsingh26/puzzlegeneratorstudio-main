from pages.coming_soon import ComingSoonPage


class NumberPuzzlePage(ComingSoonPage):
    def __init__(self, parent):
        super().__init__(parent, "#", "Number Puzzle", "Slide tiles, spot patterns, and find the cleanest path from scramble to solved.",
                         ["3×3 and 4×4 boards", "Move counter and timer", "Personal best tracking"], "VERSION 3.0")
