from jcx.text.txt_json import from_json, to_json

from jvi.geo.size2d import *


def test_size() -> None:
    s1 = Size(width=10, height=10)
    s2 = Size(width=20, height=20)
    s21 = Size(width=20, height=10)
    s23 = Size(width=20, height=30)
    s42 = Size(width=40, height=20)

    # test scale_in
    assert s2.scale_in(s2) == s2
    assert s2.scale_in(s1) == s1
    assert s42.scale_in(s23) == s21


def test_normalize_absolutize() -> None:
    size = Size(width=16, height=16)
    s1 = Size(width=4, height=4)
    s2 = s1.normalize(size)
    assert s2 == Size(width=1 / 4, height=1 / 4)
    s2.absolutize_me(size)
    assert s2 == s1


def test_and_or() -> None:
    s0 = Size(width=16, height=5)
    s1 = Size(width=4, height=16)

    assert s0 | s1 == Size(width=16, height=16)
    assert s0 & s1 == Size(width=4, height=5)

    s2 = s0.clone()
    s2 |= s1

    assert s2 == Size(width=16, height=16)

    s9 = Size(width=9, height=9)
    s3 = Size(width=3, height=3)
    assert s3 * s3 == s9
    assert s9 / s3 == s3


def test_scale() -> None:
    s1 = Size(width=1, height=1)
    s2 = Size(width=2, height=2)
    s = s1.scale(2)
    s1.scale_me(2)
    assert s == s2
    assert s1 == s2

    s1 = Size(width=1, height=1)
    s1.scale_me((2, 3))
    assert s1 == Size(width=2, height=3)


def test_parse() -> None:
    assert resolutions["FHD"] == Size(width=1920, height=1080)

    s0 = size_parse("1920x1080")
    assert s0 == Size(width=1920, height=1080)
    s1 = size_parse("640X480")
    assert s1 == Size(width=640, height=480)


def test_io() -> None:
    s = to_json(SIZE_VGA)
    vga = from_json(s, Size).unwrap()
    assert vga == Size(width=640, height=480)

    assert vga.clone() == Size(width=640, height=480)
