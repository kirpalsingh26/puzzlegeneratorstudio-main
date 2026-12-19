# ==========================================================
# Puzzle Generator Studio
# Sudoku Solver
# ==========================================================

from sudoku.validator import SudokuValidator


class SudokuSolver:
    """
    Sudoku Solver using the Backtracking Algorithm.

    Responsibilities
    ----------------
    • Solve Sudoku Puzzle
    • Find Empty Cells
    • Validate Moves
    • Fill the Board
    """

    # ======================================================
    # Constructor
    # ======================================================

    def __init__(self):
        """
        Initialize Sudoku Solver.
        """
        self.validator = SudokuValidator()

    # ======================================================
    # Solve Sudoku
    # ======================================================

    def solve(self, board):
        """
        Solves the Sudoku puzzle using Backtracking.

        Parameters
        ----------
        board : list[list[int]]

        Returns
        -------
        bool
            True  -> Puzzle Solved
            False -> No Solution Exists
        """

        # ---------------------------------------------
        # Find an Empty Cell
        # ---------------------------------------------

        empty_cell = self.validator.find_empty_cell(board)

        # ---------------------------------------------
        # Puzzle Completed
        # ---------------------------------------------

        if empty_cell is None:
            return True

        row, col = empty_cell

        # ---------------------------------------------
        # Try Numbers 1 → 9
        # ---------------------------------------------

        for number in range(1, 10):

            if self.validator.is_valid_move(
                board,
                row,
                col,
                number
            ):

                # ---------------------------------
                # Place Number
                # ---------------------------------

                board[row][col] = number

                # ---------------------------------
                # Solve Remaining Puzzle
                # ---------------------------------

                if self.solve(board):
                    return True

                # ---------------------------------
                # Backtrack
                # ---------------------------------

                board[row][col] = 0

        # ---------------------------------------------
        # No Number Fits
        # ---------------------------------------------

        return False

    # ======================================================
    # Check if Solvable
    # ======================================================

    def is_solvable(self, board):
        """
        Returns True if puzzle is solvable.
        """

        board_copy = [

            row.copy()

            for row in board

        ]

        return self.solve(board_copy)

    # ======================================================
    # Count Empty Cells
    # ======================================================

    @staticmethod
    def count_empty_cells(board):
        """
        Counts empty cells in Sudoku.
        """

        count = 0

        for row in board:

            count += row.count(0)

        return count

    # ======================================================
    # Get Sudoku Solution
    # ======================================================

    def get_solution(self, board):
        """
        Returns solved Sudoku board.

        If puzzle is unsolvable,

        returns None.
        """

        board_copy = [

            row.copy()

            for row in board

        ]

        if self.solve(board_copy):
            return board_copy

        return None