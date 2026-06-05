# Author: James Cecconi
# GitHub username: jimcec
# Date: 3/1/2026
# Description:   the classes and logic for an animal-themed board game. includes the base Piece class and
#                specific subclasses (Pika, Trilobite, Wombat, Beluga) with piece specific movement rules. the main
#                AnimalGame class manages the 7x7 board state, turn order, validation, and win conditions.




class Piece:
    """
    base clss representing a game piece
    """
    def __init__(self, side):
        """
        Initializes the Piece.
        Parameters:
            1. side (str) - the side the piece belongs to (TANGERINE or AMETHYST)
        """
        self._side = side

    def get_side(self):
        """returns the side of the piece"""
        return self._side

    def check_movement(self, start_square, end_square, board):
        """
        Determines if a move is valid according to the specific rules for a piece and the state of the board.
        Parameters:
             1. start_square (str) - coordinates of the starting square
             2. end_square (str) - coordinates of the ending square
             3. board (list) - this is the current board state, checks for pieces that may block a move
        Returns:
            True if a move is valid, False otherwise.
        """
        pass


class Pika(Piece):
    """
    This class represents the Pika piece. It inherits from Piece. This class contains the piece logic for how the Pika
    is able to move according to the rules (orthogonal, 4 distance, sliding).
    """
    def __init__(self, side):
        super().__init__(side)
        self._name = 'Pika'
        self._locomotion = 'sliding'

    def get_name(self):
        """returns name of piece"""
        return self._name

    def check_movement(self, start_square, end_square, board):
        """
        Determines if a move is valid for the Pika Piece.
        Parameters:
             1. start_square (str) - coordinates of the starting square
             2. end_square (str) - coordinates of the ending square
             3. board (list) - this is the current board state, checks for pieces that may block a move
        Returns:
            True if a move is valid for Pika piece, False otherwise.
        """
        start_col = ord(start_square[0].lower()) - ord('a')
        start_row = int(start_square[1]) - 1
        end_col = ord(end_square[0].lower()) - ord('a')
        end_row = int(end_square[1]) - 1

        row_diff = abs(start_row - end_row)
        col_diff = abs(start_col - end_col)

        # alternate move - exactly 1 space diagonal
        if row_diff == 1 and col_diff == 1:
            return True

        # must be orthogonal
        if not ((row_diff == 0 and col_diff > 0) or (row_diff > 0 and col_diff == 0)):
            return False

        # max distance 4
        if row_diff > 4 or col_diff > 4:
            return False

        # sliding check
        step_row = 0 if row_diff == 0 else (1 if end_row > start_row else -1)
        step_col = 0 if col_diff == 0 else (1 if end_col > start_col else -1)

        curr_row = start_row + step_row
        curr_col = start_col + step_col

        while curr_row != end_row or curr_col != end_col:
            if board[curr_row][curr_col] is not None:
                return False
            curr_row += step_row
            curr_col += step_col

        return True


class Trilobite(Piece):
    """
    This class represents the Trilobite piece. It inherits from Piece. This class contains the piece logic for how the
    Trilobite is able to move according to the rules (diagonal, 2 distance, sliding)
    """

    def __init__(self, side):
        super().__init__(side)
        self._name = 'Trilobite'
        self._locomotion = 'sliding'

    def get_name(self):
        """returns name of piece"""
        return self._name

    def check_movement(self, start_square, end_square, board):
        """
        Determines if a move is valid according to the specific rules for the Trilobite and the state of the board.
        Parameters:
             1. start_square (str) - coordinates of the starting square
             2. end_square (str) - coordinates of the ending square
             3. board (list) - this is the current board state, checks for pieces that may block a move
        Returns:
            True if a move is valid for Trilobite piece, False otherwise.
        """
        start_col = ord(start_square[0].lower()) - ord('a')
        start_row = int(start_square[1]) - 1
        end_col = ord(end_square[0].lower()) - ord('a')
        end_row = int(end_square[1]) - 1

        row_diff = abs(start_row - end_row)
        col_diff = abs(start_col - end_col)

        # alternate move - exactly 1 space orthogonal
        if (row_diff == 1 and col_diff == 0) or (row_diff == 0 and col_diff == 1):
            return True

        # must be diagonal and distance up to 2
        if row_diff != col_diff or row_diff == 0 or row_diff > 2:
            return False

        # sliding check - if distance is 2, check the exactly 1 intermediate square
        if row_diff == 2:
            mid_row = (start_row + end_row) // 2
            mid_col = (start_col + end_col) // 2
            if board[mid_row][mid_col] is not None:
                return False

        return True


class Wombat(Piece):
    """
    This class represents the Wombat piece. It inherits from Piece. This class contains the piece logic for how the
    Wombat is able to move according to the rules (orthogonal, 1 distance, jumping)
    """

    def __init__(self, side):
        super().__init__(side)
        self._name = 'Wombat'
        self._locomotion = 'jumping'

    def get_name(self):
        """returns name of piece"""
        return self._name

    def check_movement(self, start_square, end_square, board):
        """
        Determines if a move is valid according to the specific rules for the Wombat and the state of the board.
        Parameters:
             1. start_square (str) - coordinates of the starting square
             2. end_square (str) - coordinates of the ending square
             3. board (list) - this is the current board state, checks for pieces that may block a move
        Returns:
            True if a move is valid for Wombat piece, False otherwise.
        """
        start_col = ord(start_square[0].lower()) - ord('a')
        start_row = int(start_square[1]) - 1
        end_col = ord(end_square[0].lower()) - ord('a')
        end_row = int(end_square[1]) - 1

        row_diff = abs(start_row - end_row)
        col_diff = abs(start_col - end_col)

        # orthogonal exactly 1 distance OR alternatively diagonal exactly 1 distance
        if (row_diff == 1 and col_diff == 0) or (row_diff == 0 and col_diff == 1) or (row_diff == 1 and col_diff == 1):
            return True
        return False

class Beluga(Piece):
    """
    This class represents the Beluga piece. It inherits from Piece. This class contains the piece logic for how the
    Beluga is able to move according to the rules (diagonal, 3 distance, jumping)
    """

    def __init__(self, side):
        super().__init__(side)
        self._name = 'Beluga'
        self._locomotion = 'jumping'

    def get_name(self):
        """returns name of piece"""
        return self._name

    def check_movement(self, start_square, end_square, board):
        """
        Determines if a move is valid according to the specific rules for the Beluga and the state of the board.
        Parameters:
             1. start_square (str) - coordinates of the starting square
             2. end_square (str) - coordinates of the ending square
             3. board (list) - this is the current board state, checks for pieces that may block a move
        Returns:
            True if a move is valid for Beluga piece, False otherwise.
        """
        start_col = ord(start_square[0].lower()) - ord('a')
        start_row = int(start_square[1]) - 1
        end_col = ord(end_square[0].lower()) - ord('a')
        end_row = int(end_square[1]) - 1

        row_diff = abs(start_row - end_row)
        col_diff = abs(start_col - end_col)

        # diagonal exactly 3 distance or orthogonal exactly 1 distance
        if (row_diff == 3 and col_diff == 3) or (row_diff == 1 and col_diff == 0) or (row_diff == 0 and col_diff == 1):
            return True
        return False

class AnimalGame:
    """
    This is the main class for managing the mechanics of the game and the state of the board.
    It tracks the current turn, orchestrates movement logic, and monitors the win/loss state. This class communicates
    with the Piece subclasses (Pika, Trilobite, Wombat, Beluga) to represent them on the board and to delegate
    validation of movement.
    """

    def __init__(self):
        """
        Initializes the game board, sets the initial turn to TANGERINE, sets the game state to UNFINISHED and places
        pieces in their starting positions.
        """
        self._game_state = 'UNFINISHED'
        self._turn = 'TANGERINE'
        self._board = [[None for _ in range(7)] for _ in range(7)]
        # TANGERINE pieces
        self._board[0] = [Pika('TANGERINE'), Trilobite('TANGERINE'), Wombat('TANGERINE'), Beluga('TANGERINE'),
                         Wombat('TANGERINE'), Trilobite('TANGERINE'), Pika('TANGERINE')]
        # AMETHYST pieces
        self._board[6] = [Pika('AMETHYST'), Trilobite('AMETHYST'), Wombat('AMETHYST'), Beluga('AMETHYST'),
                         Wombat('AMETHYST'), Trilobite('AMETHYST'), Pika('AMETHYST')]


    def get_game_state(self):
        """
        This method retrieves the current state of the game
        Returns:
            String - 'UNFINISHED', 'TANGERINE_WON', 'AMETHYST WON'
        """
        return self._game_state

    def make_move(self, from_square, to_square):
        """
        This method attempts to move a piece from the starting square to the starting square to the ending square.
        Parameters:
            1. from_square (str) - the coordinates of the piece to move
            2. to_square (str) - the coordinates of the destination square
        Returns:
            True if the move is valid, False if not.
        """
        # if the game is over, no more moves can be made
        if self._game_state != 'UNFINISHED':
            return False

        start_row, start_col = self.algebraic_converter(from_square)
        end_row, end_col = self.algebraic_converter(to_square)

        piece_to_move = self._board[start_row][start_col]

        # check if there's actually a piece at the start square, and if it belongs to the current turn's player
        if piece_to_move is None or piece_to_move.get_side() != self._turn:
            return False

        target_piece = self._board[end_row][end_col]

        # check if target square is occupied by same side's piece
        if target_piece is not None and target_piece.get_side() == self._turn:
            return False

        # see if the movement path/distance is valid
        if not piece_to_move.check_movement(from_square, to_square, self._board):
            return False

        # execute valid moves
        self._board[start_row][start_col] = None
        self._board[end_row][end_col] = piece_to_move

        # check for captured beluga
        if target_piece is not None and target_piece.get_name() == 'Beluga':
            self._game_state = f"{self._turn}_WON"

        # toggle whose turn it is
        if self._turn == 'TANGERINE':
            self._turn = 'AMETHYST'
        else:
            self._turn = 'TANGERINE'

        return True

    def algebraic_converter(self, square_str):
        """
        This is a helper method to convert an algebraic coordinate into row/column indices
        Parameters:
            1. square_str (str) - a string representing a square on the board (like 'a1')
        Returns:
            A tuple (row_index, col_index) that represents coordinates in a grid (board)
        """
        col_str = square_str[0].lower()
        row_str = square_str[1]

        # column a - g = 0 - 6
        col_index = ord(col_str) - ord('a')
        # row 1 - 7 = 0 - 6
        row_index = int(row_str) - 1

        return (row_index, col_index)

