from jvi.drawing.color import *


def test_rgb() -> None:
    c = Color.new(0, 0, 0)
    assert c == BLACK

    r = Color.new(255, 0, 0)
    assert r == RED


def test_as_int() -> None:
    c = Color.new(0, 0, 0)
    assert c.as_int() == 0

    r = Color.new(1, 2, 3)
    assert r.as_int() == 0x010203


def test_parse() -> None:
    s = str(CORAL)
    print(s)
    c = Color.parse(s)
    assert c == CORAL
    print(c)

    name = "dark SALMON"
    c = Color.parse(name)
    assert c == DARK_SALMON
    print(c)
