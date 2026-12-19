from pages.coming_soon import ComingSoonPage


class MazePage(ComingSoonPage):
    def __init__(self, parent):
        super().__init__(parent, "⌘", "Maze", "Every turn is a choice. Generate a maze, trace a path, and make it out with style.",
                         ["Multiple generation algorithms", "Manual play and auto-solve", "Export-ready maze designs"], "VERSION 4.0")
