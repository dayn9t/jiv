from jvi.geo.size2d import SIZE_VGA
from jvi.image.trace import trace_image
from jvi.image.util import *
from tests.consts import LENA_PATH


def test_np_shape() -> None:
    assert np_shape(SIZE_VGA) == (480, 640)


def test_points_to_mat() -> None:
    ps1 = [Point.new(1, 2), Point.new(3, 4), Point.new(5, 6)]
    mat1 = points_to_mat(ps1)
    assert mat1.shape == (1, 3, 2)

    ps2 = [[(1, 2), (3, 4), (5, 6)]]
    mat2 = np.array(ps2, dtype=np.int32)
    assert (mat1 == mat2).all()


def test_mat_to_points() -> None:
    ps1 = [Point.new(1, 2), Point.new(3, 4), Point.new(5, 6)]
    mat1 = points_to_mat(ps1)
    ps2 = mat_to_points(mat1)
    assert ps1 == ps2


def show_mask_test() -> None:
    size = SIZE_VGA
    src = ImageNda(size, 1, color=128)

    trace_image(src)

    roi = [Point.new(0.0, 0.0), Point.new(0.5, 0.5), Point.new(0.0, 0.5)]
    print("roi0", roi)
    mask = make_mask(size, roi)
    trace_image(mask)

    dst = copy_mask(src, mask)
    trace_image(dst)


def show_make_roi_surround() -> None:
    file = LENA_PATH
    im1 = ImageNda.load(file)
    trace_image(im1)

    roi = Rect.new(0.25, 0.25, 0.5, 0.5).vertexes()
    make_roi_surround_color(im1, roi, 1)
    trace_image(im1)


if __name__ == "__main__":
    # show_mask_test()
    show_make_roi_surround()
