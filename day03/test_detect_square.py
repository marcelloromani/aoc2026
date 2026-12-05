from pathlib import Path

import pytest

from board import Board
from board_loader import BoardLoader


class TestDetectSquare:

    def test_detect_square_2by2_filled(self):
        # create a 2x2 board
        sq = Board(2, 2)

        # fill every cell
        sq.fill()

        assert sq.count_squares_from_position(0, 0) == 1
        assert sq.count_squares_from_position(0, 1) == 0
        assert sq.count_squares_from_position(1, 0) == 0
        assert sq.count_squares_from_position(1, 1) == 0

    def test_detect_square_2by2_no_squares(self):
        sq = Board(2, 2)

        sq.set(0, 0)
        assert sq.count_squares_from_position(0, 0) == 0

    def test_detect_square_3by3_single(self):
        sq = Board(3, 3)
        sq.set(0, 0)
        sq.set(0, 1)
        sq.set(1, 0)
        sq.set(1, 1)
        assert sq.count_squares_from_position(0, 0) == 1

    def test_detect_square_3by3_multi_middle(self):
        sq = Board(3, 3)
        sq.set(1, 1)
        sq.set(1, 2)
        sq.set(2, 1)
        sq.set(2, 2)
        assert sq.count_squares_from_position(0, 0) == 0
        assert sq.count_squares_from_position(1, 1) == 1

    def test_detect_all_squares_3by3(self):
        sq = Board(3, 3)
        sq.set(1, 1)
        sq.set(1, 2)
        sq.set(2, 1)
        sq.set(2, 2)
        assert sq.count_squares() == 1


class TestSampleInput:

    @pytest.mark.parametrize("file", [
        "square01.txt",
        "square02.txt",
        "square03.txt",
    ])
    def test_one_square(self, file):
        file = Path(__file__).parent / "sample_input" / file
        b = BoardLoader.load_board(file)
        assert b.count_squares() == 1

    @pytest.mark.parametrize("file", [
        "square_21.txt",
        "square_22.txt",
        "square_23.txt",
        "square_24.txt",
    ])
    def test_two_squares(self, file):
        file = Path(__file__).parent / "sample_input" / file
        b = BoardLoader.load_board(file)
        assert b.count_squares() == 2

    @pytest.mark.parametrize("file", [
        "square_50.txt",
    ])
    def test_five_squares(self, file):
        file = Path(__file__).parent / "sample_input" / file
        b = BoardLoader.load_board(file)
        assert b.count_squares() == 5

    @pytest.mark.parametrize("file", [
        "square_300.txt",
    ])
    def test_thirty_squares(self, file):
        file = Path(__file__).parent / "sample_input" / file
        b = BoardLoader.load_board(file)
        assert b.count_squares() == 30
