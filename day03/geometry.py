from board import Board


class Point:
    def __init__(self, r: int, c: int):
        self.r = r
        self.c = c

    def __eq__(self, other):
        return self.r == other.r and self.c == other.c


class Delta:

    def __init__(self, delta_r: int, delta_c: int):
        self.delta_r = delta_r
        self.delta_c = delta_c

    def __eq__(self, other):
        return self.delta_r == other.delta_r and self.delta_c == other.delta_c


class Edge:
    def __init__(self, a: Point, b: Point):
        self.a = a
        self.b = b

    def __eq__(self, other):
        return self.a == other.a and self.b == other.b

    def delta(self) -> Delta:
        return Delta(
            self.b.r - self.a.r,
            self.b.c - self.a.c,
        )

    def inverse(self):
        return Edge(self.b, self.a)


class EdgeList:

    def __init__(self):
        self._edges = []

    def add(self, edge: Edge):
        edge_inv = edge.inverse()
        for item in self._edges:
            if edge == item or edge_inv == item:
                return
        self._edges.append(edge)

    def count(self):
        return len(self._edges)

    def max_row_col(self) -> tuple[int, int]:
        max_row, max_col = 0, 0
        for item in self._edges:
            if item.a.r > max_row:
                max_row = item.a.r
            if item.b.r > max_row:
                max_row = item.b.r

            if item.a.c > max_col:
                max_col = item.a.c
            if item.b.c > max_col:
                max_col = item.b.c
        return max_row, max_col

    def to_board(self) -> Board:
        rows, cols = self.max_row_col()
        b = Board(rows, cols)
        for item in self._edges:
            b.set(item.a.r, item.a.c)
            b.set(item.b.r, item.b.c)
        return b
