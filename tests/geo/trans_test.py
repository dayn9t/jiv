from jiv.geo.trans import *


def test_point_cs_trans_in_size() -> None:
    src_cs = Size(100, 100)
    dst_cs = Size(200, 200)
    p1 = Point(50, 50)
    p2 = point_cs_trans_in_size(p1, src_cs, dst_cs)

    assert p2 == Point(100, 100)


def test_point_cs_trans_in_rect() -> None:
    src_cs = Rect(10, 10, 10, 10)
    dst_cs = Rect(200, 200, 100, 100)
    p1 = Point(15, 15)
    p2 = point_cs_trans_in_rect(p1, src_cs, dst_cs)

    assert p2 == Point(250, 250)


def test_rect_cs_trans_in_size() -> None:
    src_cs = Size(100, 100)
    dst_cs = Size(200, 200)
    r1 = Rect(50, 50, 50, 50)
    r2 = rect_cs_trans_in_size(r1, src_cs, dst_cs)

    assert r2 == Rect(100, 100, 100, 100)
