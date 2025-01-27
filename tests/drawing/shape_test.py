from jvi.drawing.color import COLORS7, RED, WHITE
from jvi.drawing.shape import *
from jvi.geo.size2d import SIZE_HD
from jvi.image.image_nda import *
from jvi.image.trace import trace_image


def grid_test() -> None:
    img = ImageNda(Size.new(256, 256))
    grid(img, Size.new(16, 16), colors=COLORS7)
    trace_image(img)


def rect_test() -> None:
    im = ImageNda(SIZE_HD, color=WHITE)
    r = Rect.new(100, 100, 100, 100)
    rectangle(im, r, RED)
    trace_image(im)


if __name__ == "__main__":
    grid_test()
    # rect_test()
