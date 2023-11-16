from jvi.geo.line_segment import *
from jvi.geo.point2d import rect_vertexes


def test_intersects() -> None:
    p = rect_vertexes(0, 0, 1, 1)

    # 平行
    l01 = LineSegment(p[0], p[1])
    l12 = LineSegment(p[1], p[2])
    assert not l01.intersects(LineSegment(p[2], p[3]))
    assert not l12.intersects(LineSegment(p[3], p[0]))

    # 交叉
    assert LineSegment(p[0], p[2]).intersects(LineSegment(p[1], p[3]))
    assert LineSegment(p[1], p[3]).intersects(LineSegment(p[0], p[2]))

    # 连接
    assert LineSegment(p[0], p[1]).intersects(LineSegment(p[1], p[2]))
    assert LineSegment(p[0], p[2]).intersects(LineSegment(p[2], p[1]))


def test_intersects_polyline() -> None:
    polyline = rect_vertexes(0, 0, 10, 10)

    point_pairs = [
        (0, 0, 10, 0),
        (0, 0, -1, -1),
        (5, 5, 10, 10),
        (5, 5, 100, 10),
    ]
    for pair in point_pairs:
        assert line_segment(*pair).intersects_polyline(polyline)

    point_pairs = [
        (0, -1, 10, -1),
        (0, 1, -1, -1),
        (5, 5, -10, 10),
        (5, 5, -100, -10),
    ]
    for pair in point_pairs:
        assert not line_segment(*pair).intersects_polyline(polyline)
