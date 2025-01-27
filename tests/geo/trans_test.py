from jvi.geo.trans import *


def test_point_cs_trans_in_size() -> None:
    src_cs = Size.new(100, 100)
    dst_cs = Size.new(200, 200)
    p1 = Point.new(50, 50)
    p2 = point_cs_trans_in_size(p1, src_cs, dst_cs)

    assert p2 == Point.new(100, 100)


def test_point_cs_trans_in_rect() -> None:
    src_cs = Rect.new(10, 10, 10, 10)
    dst_cs = Rect.new(200, 200, 100, 100)
    p1 = Point.new(15, 15)
    p2 = point_cs_trans_in_rect(p1, src_cs, dst_cs)

    assert p2 == Point.new(250, 250)


def test_rect_cs_trans_in_size() -> None:
    src_cs = Size.new(100, 100)
    dst_cs = Size.new(200, 200)
    r1 = Rect.new(50, 50, 50, 50)
    r2 = rect_cs_trans_in_size(r1, src_cs, dst_cs)

    assert r2 == Rect.new(100, 100, 100, 100)
