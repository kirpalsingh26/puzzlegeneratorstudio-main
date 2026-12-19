from pages.coming_soon import ComingSoonPage


class WordSearchPage(ComingSoonPage):
    def __init__(self, parent):
        super().__init__(parent, "⌕", "Word Search", "A fresh way to find words, focus your mind, and chase a satisfying final reveal.",
                         ["Smart puzzle generation", "Categories and difficulty levels", "Hints, timer, and solution view"], "VERSION 2.0")
