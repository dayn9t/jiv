from jcx.text.txt_json import to_json, from_json
from jvi.geo.size2d import *


def test_size() -> None:
    s1 = Size(10, 10)
    s2 = Size(20, 20)
    s21 = Size(20, 10)
    s23 = Size(20, 30)
    s42 = Size(40, 20)

    # test scale_in
    assert s2.scale_in(s2) == s2
    assert s2.scale_in(s1) == s1
    assert s42.scale_in(s23) == s21


def test_normalize_absolutize() -> None:
    size = Size(16, 16)
    s1 = Size(4, 4)
    s2 = s1.normalize(size)
    assert s2 == Size(1 / 4, 1 / 4)
    s2.absolutize_me(size)
    assert s2 == s1


def test_and_or() -> None:
    s0 = Size(16, 5)
    s1 = Size(4, 16)

    assert s0 | s1 == Size(16, 16)
    assert s0 & s1 == Size(4, 5)

    s2 = s0.clone()
    s2 |= s1

    assert s2 == Size(16, 16)

    s9 = Size(9, 9)
    s3 = Size(3, 3)
    assert s3 * s3 == s9
    assert s9 / s3 == s3


def test_scale() -> None:
    s1 = Size(1, 1)
    s2 = Size(2, 2)
    s = s1.scale(2)
    s1.scale_me(2)
    assert s == s2
    assert s1 == s2

    s1 = Size(1, 1)
    s1.scale_me((2, 3))
    assert s1 == Size(2, 3)


def test_parse() -> None:
    assert resolutions['FHD'] == Size(1920, 1080)

    s0 = size_parse('1920x1080')
    assert s0 == Size(1920, 1080)
    s1 = size_parse('640X480')
    assert s1 == Size(640, 480)


def test_io() -> None:
    s = to_json(SIZE_VGA)
    vga = from_json(s, Size)
    assert vga == SIZE_VGA

    assert vga.clone() == SIZE_VGA
