from typing import Optional, Generic

from jiv.geo.gp import *
from jiv.geo.rectangle import Rect


@dataclass
class Size1:
    width: int
    height: int

    @staticmethod
    def area() -> int:
        return 0


class Foo:
    @staticmethod
    def size() -> ISize2D:
        return Size1(0, 0)


def test_size() -> None:
    r0 = Rect.zero()
    r1 = Rect.one()
    assert same_size(r0, r0)
    assert same_size(r1, r1)
    assert not same_size(r0, r1)

    assert same_size(Foo, r0)
    assert not same_size(Foo, r1)


def test_area() -> None:
    r0 = Rect.zero()
    r1 = Rect.one()
    assert area(r0) == 0
    assert area(r1) == 1

    s0 = r0.size()
    assert area(s0) == 0

    assert area(Foo) == 0


class Box(Protocol):
    content: object


class IntBox:
    content: int


def takes_box(box: Box) -> None:
    pass


# def test_prop() -> None:
#    takes_box(IntBox(0))


class TreeLike(Protocol):
    value: int

    @property
    def left(self) -> Optional['TreeLike']:
        return None

    @property
    def right(self) -> Optional['TreeLike']:
        return None


class SimpleTree:
    def __init__(self, value: int) -> None:
        self.value = value
        self.left: Optional['SimpleTree'] = None
        self.right: Optional['SimpleTree'] = None


def test_tree() -> None:
    _root: TreeLike = SimpleTree(0)  # OK


def test_gg() -> None:
    m: dict[int, str] = {}
    for i in range(5):
        m[i] = i


T = TypeVar('T')


class Stack(Generic[T]):
    def __init__(self) -> None:
        # Create an empty list with items of type T
        self.items: list[T] = []

    def push(self, item: T) -> None:
        self.items.append(item)

    def pop(self) -> T:
        return self.items.pop()

    def empty(self) -> bool:
        return not self.items


StackI = Stack[int]


def test_stack() -> None:
    stack = StackI()
    stack.push(2)
    stack.pop()
    stack.push('x')


def test_self() -> None:
    T = TypeVar('T', bound='Shape')

    class Shape:
        def set_scale(self: T, scale: float) -> T:
            self.scale = scale
            return self

    class Circle(Shape):
        def set_radius(self, r: float) -> 'Circle':
            self.radius = r
            return self

    class Square(Shape):
        def set_width(self, w: float) -> 'Square':
            self.width = w
            return self

    circle: Circle = Circle().set_scale(0.5).set_radius(2.7)
    square: Square = Square().set_scale(0.5).set_width(3.2)
