import unittest
from AnimalGame import AnimalGame


class TestAnimalGame(unittest.TestCase):
    """
    unit tests for the AnimalGame and Piece classes to verify rules and constraints.
    """

    def test_valid_distances(self):
        """
        tests that pieces only move valid distances.
        verifies sliding pieces can move less than their full range,
        and jumping pieces cannot move beyond or less than their exact range.
        """
        game = AnimalGame()
        # tangerine pika (sliding, max 4) successfully moves 2 spaces (a1 to a3)
        self.assertTrue(game.make_move('a1', 'a3'))

        # amethyst wombat (jumping, exact 1) fails to move 2 spaces (c7 to c5)
        self.assertFalse(game.make_move('c7', 'c5'))

        # amethyst wombat successfully moves exactly 1 space (c7 to c6)
        self.assertTrue(game.make_move('c7', 'c6'))

    def test_valid_directions(self):
        """
        tests that pieces only move valid directions.
        verifies diagonal pieces can move one square orthogonally,
        and orthogonal pieces can move one square diagonally.
        """
        game = AnimalGame()
        # tangerine pika (orthogonal piece) successfully moves 1 square diagonally
        self.assertTrue(game.make_move('a1', 'b2'))

        # amethyst trilobite (diagonal piece) successfully moves 1 square orthogonally
        self.assertTrue(game.make_move('b7', 'b6'))

        # tangerine trilobite (diagonal piece) fails to move 2 squares orthogonally
        self.assertFalse(game.make_move('f1', 'f3'))

    def test_blocking_and_jumping(self):
        """
        tests that sliding pieces are blocked by intervening pieces,
        but jumping pieces are not.
        """
        game = AnimalGame()
        # jumping piece - tangerine beluga (d1) jumps over friendly pieces to g4
        self.assertTrue(game.make_move('d1', 'g4'))

        # amethyst pika (a7) slides to a4 to set up a block
        self.assertTrue(game.make_move('a7', 'a4'))

        # tangerine pika (a1) tries to slide to a5.
        # the path includes a4, which is now occupied by the amethyst pika. it should fail.
        self.assertFalse(game.make_move('a1', 'a5'))

    def test_captures(self):
        """
        tests that captures are handled correctly, including that players
        cannot capture their own pieces.
        """
        game = AnimalGame()
        #  tangerine pika (a1) fails to capture wombat of same team (c1) (distance 2 orthogonal)
        self.assertFalse(game.make_move('a1', 'c1'))

        # set up enemy capture sequence
        self.assertTrue(game.make_move('a1', 'a4'))  # tangerine moves pika
        self.assertTrue(game.make_move('a7', 'a5'))  # amethyst moves pika

        # tangerine captures amethyst pika at a5
        self.assertTrue(game.make_move('a4', 'a5'))

        # verify the piece at a5 now belongs to tangerine
        piece = game._board[4][0]  # a5 is row 4, col 0
        self.assertIsNotNone(piece)
        self.assertEqual(piece.get_side(), 'TANGERINE')

    def test_turn_order(self):
        """
        tests that turn order is handled correctly (tangerine first, then amethyst).
        """
        game = AnimalGame()
        # amethyst tries to move out of turn first
        self.assertFalse(game.make_move('a7', 'a6'))

        # tangerine makes a valid move
        self.assertTrue(game.make_move('a1', 'a4'))

        # tangerine tries to move again out of turn (double turn)
        self.assertFalse(game.make_move('a4', 'a5'))

        # amethyst makes a valid move on their correct turn
        self.assertTrue(game.make_move('b7', 'b6'))

    def test_game_state(self):
        """
        tests that the get_game_state() method correctly reports the game state,
        and that moves are disallowed after the game is won.
        """
        game = AnimalGame()
        # initial state should be unfinished
        self.assertEqual(game.get_game_state(), 'UNFINISHED')

        # execute capture setup
        self.assertTrue(game.make_move('d1', 'g4'))  # tangerine beluga
        self.assertTrue(game.make_move('c7', 'c6'))  # amethyst wombat

        # tangerine beluga captures amethyst beluga at d7
        self.assertTrue(game.make_move('g4', 'd7'))

        # state should now report tangerine_won
        self.assertEqual(game.get_game_state(), 'TANGERINE_WON')

        # further moves should be rejected now that the game is over
        self.assertFalse(game.make_move('a7', 'a6'))


if __name__ == '__main__':
    unittest.main()
