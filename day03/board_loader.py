from pathlib import Path

from board import Board


class BoardLoader:

    @staticmethod
    def rows_cols(file: Path) -> tuple[int, int]:
        lines = BoardLoader._read_file(file)
        return BoardLoader._rows_cols_from_lines(lines)

    @staticmethod
    def _read_file(file: Path) -> list[str]:
        return file.read_text().splitlines()

    @staticmethod
    def _rows_cols_from_lines(lines: list[str]) -> tuple[int, int]:
        return len(lines), len(lines[0])

    @staticmethod
    def load_board(file: Path) -> Board:
        lines = BoardLoader._read_file(file)
        rows, cols = BoardLoader._rows_cols_from_lines(lines)
        b = Board(rows, cols)
        for r in range(rows):
            line = lines[r]
            for c in range(cols):
                if line[c] == '#':
                    b.set(r, c)

        return b
