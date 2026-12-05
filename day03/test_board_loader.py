from board_loader import BoardLoader
from pathlib import Path
from pathlib import Path

from board_loader import BoardLoader


class TestBoardLoader:

    def test_rows_cols(self):
        file = Path(__file__).parent / "square01.txt"
        assert BoardLoader.rows_cols(file) == (5, 5)

    def test_load_board(self):
        file = Path(__file__).parent / "square01.txt"
        b = BoardLoader.load_board(file)

        assert b.is_filled(0, 0)
        assert b.is_filled(0, 4)
        assert b.is_filled(4, 0)
        assert b.is_filled(4, 4)
