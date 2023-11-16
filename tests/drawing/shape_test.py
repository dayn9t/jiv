from jiv.drawing.color import COLORS7, RED, WHITE
from jiv.drawing.shape import *
from jiv.geo.size2d import SIZE_HD
from jiv.image.image_nda import *
from jiv.image.trace import trace_image


def grid_test() -> None:
    img = ImageNda(Size(256, 256))
    grid(img, Size(16, 16), colors=COLORS7)
    trace_image(img)


def rect_test() -> None:
    im = ImageNda(SIZE_HD, color=WHITE)
    r = Rect(100, 100, 100, 100)
    rectangle(im, r, RED)
    trace_image(im)


if __name__ == '__main__':
    # grid_test()
    rect_test()
