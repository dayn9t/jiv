from jvi.geo.rectangle import *


def test_rect_bounding() -> None:
    p1 = Point.new(1, 1)
    p2 = Point.new(2, 2)
    p3 = Point.new(3, 3)
    p4 = Point.new(4.0, 4.0)

    ps = [p1]
    r = Rect.bounding(ps)
    assert r == Rect(x=1, y=1)

    ps = [p3, p1, p2]
    r = Rect.bounding(ps)
    assert r == Rect.new(1, 1, 2, 2)

    ps = [p3, p1, p4]
    r = Rect.bounding(ps)
    assert r == Rect.new(1, 1, 3, 3)


def test_rect_intersect() -> None:
    r1 = Rect.new(0, 0, 10, 10)
    r2 = Rect.new(0, 0, 20, 20)
    r24 = Rect.new(20, 20, 20, 20)
    r34 = Rect.new(30, 30, 10, 10)
    r35 = Rect.new(30, 30, 20, 20)

    assert r1.intersect(r1) == r1
    assert r1.intersect(r2) == r1
    assert r2.intersect(r1) == r1
    assert r24.intersect(r35) == r34


def test_rect_unite() -> None:
    r1 = Rect.new(0, 0, 10, 10)
    r2 = Rect.new(0, 0, 20, 20)
    r24 = Rect.new(20, 20, 20, 20)
    r35 = Rect.new(30, 30, 20, 20)
    r25 = Rect.new(20, 20, 30, 30)

    assert r1.unite(r1) == r1
    assert r1.unite(r2) == r2
    assert r2.unite(r1) == r2
    assert r24.unite(r35) == r25


def test_rect_normalize() -> None:
    size = Size.new(16, 16)
    r1 = Rect.new(4, 4, 8, 8)
    r2 = r1.normalize(size)
    print(r2)
    r3 = r2.absolutize(size)
    print(r3)
    print(r1)
    r4 = Rect.from_ltrb(Point.new(0, 0), Point.new(1, 1))
    print("r4:", r4)


def test_to_tiles() -> None:
    rect = Rect.new(0, 0, 2, 2)
    rs = rect.to_tiles(2, 2)
    assert rs[0] == Rect.one()
    assert rs[1] == Rect.new(1, 0, 1, 1)
    assert rs[2] == Rect.new(0, 1, 1, 1)
    assert rs[3] == Rect.new(1, 1, 1, 1)

    rect = Rect.new(0, 0, 5, 5)
    rs = rect.to_center_tiles(Size.new(2, 2))
    assert rs[0] == Rect.new(0.5, 0.5, 2, 2)
    assert rs[1] == Rect.new(2.5, 0.5, 2, 2)
    assert rs[2] == Rect.new(0.5, 2.5, 2, 2)
    assert rs[3] == Rect.new(2.5, 2.5, 2, 2)

    rect = Rect.new(0, 0, 1280, 720)
    rs = rect.to_center_tiles(Size.new(224, 224))
    print(rs)


def test_letterbox() -> None:
    src = Size.new(64, 64)
    dst = Size.new(200, 200)
    roi = letterbox(src, dst)
    print(roi)

    src = Size.new(60, 30)
    dst = Size.new(200, 200)
    roi = letterbox(src, dst)
    print(roi)

    src = Size.new(64, 64)
    dst = Size.new(400, 200)
    roi = letterbox(src, dst)
    print(roi)


def test_point_trans() -> None:
    p0 = Point.new(50, 50)
    r = Rect.new(0, 0, 100, 100)
    p1 = point_trans(p0, r)
    print(p1)

    r = Rect.new(50, 50, 100, 100)
    p1 = point_trans(p0, r)
    print(p1)


def test_random_point() -> None:
    s = Size.new(1000, 1000)
    r = Rect.from_size(s)
    for _i in range(100):
        p1 = random_point(s)
        p2 = random_point(r)
        assert p1 != p2  # TODO: 存在相等可能
        assert r.contains(p1)
        assert r.contains(p2)
