from jvi.drawing.color import random_color
from jvi.drawing.shape import polylines
from jvi.image.struct import *
from jvi.image.trace import trace_image
from tests.consts import LENA_PATH


def show_mask_boxes() -> None:
    f = LENA_PATH
    im_c1 = ImageNda.load(f, cv2.IMREAD_GRAYSCALE)
    im_c3 = ImageNda.load(f, 1)
    print(im_c1.shape())
    print(im_c3.shape())

    polygons = find_polygons(im_c1, 1600)

    for p in polygons:
        polylines(im_c3, p, random_color(), 2)
    trace_image(im_c3)


if __name__ == "__main__":
    show_mask_boxes()
