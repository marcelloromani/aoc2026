import pytest

from board import Board


class TestBoard:

    def test_create_empty_board(self):
        b = Board(0, 0)
        assert b.rows == 0
        assert b.cols == 0

    def test_fill_empty_board(self):
        b = Board(0, 0)
        b.fill()

    def test_empty_board_raises_if_invalid_position(self):
        b = Board(0, 0)

        with pytest.raises(ValueError):
            b.is_filled(0, 0)

        with pytest.raises(ValueError):
            b.count_squares_from_position(0, 0)

    def test_set_cell(self):
        b = Board(4, 4)
        b.set(2, 3)
        assert b.is_filled(2, 3)
        assert not b.is_filled(3, 3)


class TestEdgeListBuilder:

    def test_2by2_square(self):
        b = Board(2, 2)
        b.fill()
        el = b.edges()
        assert el.count() == 4


    def test_3b3_triangle(self):
        b = Board(3, 3)
        b.set(0, 0)
        b.set(0, 2)
        b.set(2, 0)
        el = b.edges()
        assert el.count() == 3
