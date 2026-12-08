# pick a filled cell
# calculate the slope with every other filled cell
# (r0,c0), (r1,c1), slope s
# if you find two point pairs with the same slope, they're candidates for being part of a square
# (r2, c2), (r3, c3), slope s
# A..B
# ....
# ....
# C..D
# if B,D and A,C also exist and both have the same slope, we have found a square
#
# data structure:
# Point(row, column)
# Slope(delta_row, delta_column)
# Line(Point, Point, Slope)
# lines that go from A,B and B,A should be simplified to just one (they are the same)
# slope is not required: if the points coincide, the slope would be the same
# but... it could be useful to speed up the search
from geometry import Delta
from geometry import Edge
from geometry import EdgeList
from geometry import Point


class TestPoint:

    def test_equality(self):
        a = Point(1, 2)
        b = Point(1, 2)
        assert a == b


class TestDelta:

    def test_equality(self):
        a = Delta(1, 2)
        b = Delta(1, 2)
        assert a == b


class TestEdge:

    def test_equality(self):
        a = Edge(Point(1, 2), Point(0, 4))
        b = Edge(Point(1, 2), Point(0, 4))
        assert a == b

    def test_delta_hor_line(self):
        a = Edge(Point(0, 0), Point(0, 5))
        b = Edge(Point(1, 0), Point(1, 5))
        assert a.delta() == b.delta()

    def test_delta_hor_line_shorter(self):
        a = Edge(Point(0, 0), Point(0, 5))
        b = Edge(Point(1, 1), Point(1, 5))
        assert a.delta() != b.delta()

    def test_delta_down_slope(self):
        a = Edge(Point(0, 0), Point(1, 4))
        b = Edge(Point(1, 0), Point(2, 4))
        assert a.delta() == b.delta()

    def test_delta_up_slope(self):
        a = Edge(Point(3, 0), Point(0, 2))
        b = Edge(Point(4, 2), Point(1, 4))
        assert a.delta() == b.delta()

    def test_inverse(self):
        a = Edge(Point(3, 0), Point(0, 2))
        b = a.inverse()
        assert b == Edge(Point(0, 2), Point(3, 0))


class TestEdgeList:

    def test_count(self):
        edges = EdgeList()
        a = Edge(Point(3, 0), Point(0, 2))
        edges.add(a)
        assert edges.count() == 1

    def test_coalesce_duplicate(self):
        edges = EdgeList()
        a = Edge(Point(1, 2), Point(0, 4))
        b = Edge(Point(3, 2), Point(2, 5))
        edges.add(a)
        edges.add(b)
        edges.add(a)
        assert edges.count() == 2

    def test_find_ninety_degrees_companion(self):
        edges = EdgeList()
        a = Edge(Point(1, 0), Point(0, 3))
        b = Edge(Point(4, 1), Point(3, 4))
        c = Edge(Point(1, 0), Point(4, 1))
        b = Edge(Point(3, 4), Point(0, 3))

        r = Edge(Point(1, 0), Point(3, 4))
        s = Edge(Point(4, 1), Point(0, 3))

        edges.add(a)
        board = edges.to_board()
        board.print()

class TestRotatedSquares:

    def test_edge_with_same_slop(self):
        pass
