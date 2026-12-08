from geometry import EdgeList, Edge


class Board:

    def __init__(self, rows, cols):
        self._rows: int = rows
        self._cols: int = cols
        self._board: list[list[bool]] = self._create_filled_board(rows, cols, False)

    @staticmethod
    def _create_filled_board(rows: int, cols: int, value: bool) -> list[list[bool]]:
        return [[value for _ in range(cols)] for _ in range(rows)]

    @property
    def rows(self) -> int:
        return self._rows

    @property
    def cols(self) -> int:
        return self._cols

    def fill(self):
        self._board = self._create_filled_board(self._rows, self._cols, True)

    def empty(self):
        self._board = self._create_filled_board(self._rows, self._cols, False)

    def is_filled(self, r: int, c: int) -> bool:
        # return True if the cell at row r and column c is filled
        if r >= self.rows or c >= self.cols:
            raise ValueError("invalid position")
        return self._board[r][c]

    def set(self, r: int, c: int) -> None:
        self._board[r][c] = True

    def count_squares_from_position(self, r: int, c: int) -> int:
        # Let's start from r0,c0 which is filled
        # we start searching for the first filled cell on row r0 and column c0
        # in pseudocode, at every step i we check the cells at (r0, c0+i) and (c0, r0+i)
        # if any of the searches finds a filled cell but the other does not, we do not have a square at A
        # if both searches find a filled cell , then we check (r0+i, c0+i)
        # if it's filled, we hae a square, otherwise we don't.

        # number of squares detected starting from the provided cell
        square_count: int = 0

        if not self.is_filled(r, c):
            return square_count

        remaining_cols: int = self.cols - r
        remaining_rows: int = self.rows - c

        max_step: int = min(remaining_rows, remaining_cols)
        if max_step <= 0:
            return square_count

        for i in range(1, max_step):
            hor_filled_found: bool = self.is_filled(r, c + i)
            vert_filled_found: bool = self.is_filled(r + i, c)

            if hor_filled_found and vert_filled_found:
                opposite_corner_filled: bool = self.is_filled(r + i, c + i)
                if opposite_corner_filled:
                    square_count += 1

        return square_count

    def count_squares(self) -> int:
        count = 0
        for r in range(self.rows):
            for c in range(self.cols):
                count += self.count_squares_from_position(r, c)
        return count

    def print(self):
        for r in range(self.rows):
            row = ""
            for c in range(self.cols):
                if self._board[r][c]:
                    row += "#"
                else:
                    row += "."
            print(row)

    def edges(self) -> EdgeList:
        el = EdgeList()
        for r in range(self.rows):
            for c in range(self.cols):

                if self.is_filled(r, c):
                    for c1 in range(c + 1, self.cols):
                        if self.is_filled(r, c1):
                            el.add(
                                Edge.from_coords(
                                    r, c,
                                    r, c1,
                                )
                            )
                    for r1 in range(r + 1, self.rows):
                        for c1 in range(self.cols):
                            if self.is_filled(r1, c1):
                                el.add(
                                    Edge.from_coords(
                                        r, c,
                                        r1, c1,
                                    )
                                )
        return el

    @staticmethod
    def from_edgelist(edge_list: EdgeList):
        rows, cols = edge_list.max_row_col()
        b = Board(rows, cols)
        for item in edge_list._edges:
            b.set(item.a.r, item.a.c)
            b.set(item.b.r, item.b.c)
        return b
