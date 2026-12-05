
import unittest
import math
import random

from game_search import (
    check_winner,
    minimax,
    alpha_beta,
    heuristic_alpha_beta,
    mcts
)


class TestGameSearch(unittest.TestCase):

    def test_x_winning_move(self):
        board = ["X", "X", " ",
                 "O", "O", " ",
                 " ", " ", " "]

        score, move = minimax(board, "X")
        self.assertEqual(move, 2)
        self.assertEqual(score, 1)

    def test_alpha_beta_winning_move(self):
        board = ["X", "X", " ",
                 "O", "O", " ",
                 " ", " ", " "]

        score, move = alpha_beta(
            board, "X", -math.inf, math.inf
        )

        self.assertEqual(move, 2)
        self.assertEqual(score, 1)

    def test_heuristic_alpha_beta(self):
        board = ["X", "X", " ",
                 "O", "O", " ",
                 " ", " ", " "]

        score, move = heuristic_alpha_beta(
            board, "X", 3, -math.inf, math.inf
        )

        self.assertEqual(move, 2)

    def test_draw(self):
        board = ["X", "O", "X",
                 "X", "O", "O",
                 "O", "X", "X"]

        self.assertEqual(check_winner(board), "Draw")

    def test_mcts_legal_move(self):
        board = [" "] * 9

        random.seed(42)
        move = mcts(board, "X", 100)

        self.assertIn(move, range(9))
        self.assertEqual(board[move], " ")

    def test_winner_detection(self):
        board = ["X", "X", "X",
                 "O", "O", " ",
                 " ", " ", " "]

        self.assertEqual(check_winner(board), "X")


if __name__ == "__main__":
    unittest.main()
