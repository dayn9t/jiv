from jvi.geo.point2d import *
from jvi.geo.size2d import SIZE_8K


def test_clone() -> None:
    p1 = Point(x=1, y=1)
    p2 = p1.clone()
    assert p1 == p2


def test_add() -> None:
    p1 = Point(x=1, y=1)
    p2 = Point(x=2, y=2)
    assert p1 + p1 == p2

    p1 += p1
    assert p1 == p2


def test_closest_point() -> None:
    arr = rect_vertexes(0, 0, 10, 10)

    p = Point(x=4, y=7)
    _d2, p1 = closest_point(p, arr)
    assert p1 == Point(x=0, y=10)

    p = Point(x=6, y=3)
    _d2, p1 = closest_point(p, arr)
    assert p1 == Point(x=10, y=0)


def test_insert_closest() -> None:
    arr = rect_vertexes(0, 0, 10, 10)
    print(arr)
    p0 = arr[0]
    p1 = Point(x=1, y=2)

    insert_closest(arr, p0, p1)
    print(arr)

    arr = rect_vertexes(0, 0, 10, 10)
    p0 = arr[0]
    p1 = Point(x=2, y=1)

    insert_closest(arr, p0, p1)
    print(arr)


def test_inside() -> None:
    from jvi.geo.rectangle import Rect

    p = Point(x=0.5, y=0.5)
    ps = Rect.one().vertexes()
    assert p.inside(ps)
    assert not p.outside(ps)

    p = Point(x=1.5, y=1.5)
    assert p.outside(ps)
    assert not p.inside(ps)


def test_normalize() -> None:
    p = SIZE_8K.to_point()
    p.normalize_me(SIZE_8K)
    assert p == Point.one()
