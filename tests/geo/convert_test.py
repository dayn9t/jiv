from jiv.geo.convert import *


def test_point() -> None:
    # 有效值测试
    p11 = Point(1, 1)
    ps = [p11, [1, 1], (1, 1)]

    for p in ps:
        p = to_point(p).unwrap()
        assert p == p11

    # 无效值测试
    ps = [1, [1], (1, 1, 1)]
    for p in ps:
        r = to_point(p)
        assert r.is_err()


def test_points() -> None:
    # 有效值测试
    ps1 = [Point(1, 1), Point(1, 2)]
    pss = [
        ps1,
        [[1, 1], (1, 2)],
        ((1, 1), (1, 2)),
    ]

    for ps in pss:
        ps = to_points(ps).unwrap()
        assert ps == ps1

    # 无效值测试
    pss = [
        [[1, 1], "str"],
        "strs",
        1
    ]
    for ps in pss:
        r = to_points(ps)
        assert r.is_err()
