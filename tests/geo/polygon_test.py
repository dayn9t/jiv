from jvi.geo.line_segment import line_segment
from jvi.geo.polygon import *


def test_insert_best() -> None:
    p = Polygon()
    assert len(p) == 0

    i = p.insert_best(Point.new(0, 0))
    assert len(p) == 1
    assert i == 0

    i = p.insert_best(Point.new(10, 0))
    assert len(p) == 2
    assert i == 1

    i = p.insert_best(Point.new(10, 10))
    assert len(p) == 3
    assert i == 2

    i = p.insert_best(Point.new(0, 10))
    assert len(p) == 4
    assert i == 3

    i = p.insert_best(Point.new(1, 5))
    assert len(p) == 5
    assert i == 4

    i = p.insert_best(Point.new(9, 5))
    assert len(p) == 6
    assert i == 2

    i = p.insert_best(Point.new(5, -10))
    assert len(p) == 7
    assert i == 1

    i = p.insert_best(Point.new(5, 100))
    assert len(p) == 8
    assert i == 5

    # p = rect_polygon(Rect.new(0, 0, 10, 10))
    # p.insert_best()

    # assert borders[0] == line_segment(0, 0, 1, 0)
    # assert borders[3] == line_segment(0, 1, 0, 0)


def test_border() -> None:
    p = rect_polygon(Rect.new(0, 0, 1, 1))
    assert p
    borders = p.borders()
    assert borders[0] == line_segment(0, 0, 1, 0)
    assert borders[3] == line_segment(0, 1, 0, 0)
