from jvi.drawing.color import BLACK, COLORS7, RED, WHITE
from jvi.geo.point2d import Point
from jvi.geo.size2d import SIZE_VGA
from jvi.image.proc import *
from jvi.image.trace import trace_image

SIZE = Size.new(64, 32)


def test_resize() -> None:
    s1 = Size.new(10, 10)
    s2 = Size.new(20, 20)
    s3 = Size.new(30, 30)
    s23 = Size.new(20, 30)

    src = ImageNda(s1)

    dst = ImageNda(s2)
    dst = resize(src, dst)
    assert dst.size() == s2

    dst = resize(src, dst, scale=3)
    assert dst.size() == s3

    dst = resize(src, dst, scale=(2, 3))
    assert dst.size() == s23

    dst = ImageNda(s2)
    dst = resize(src, dst, dst_size=s23)
    assert dst.size() == s23


def test_resize_to_box() -> None:
    im48 = ImageNda(Size.new(4, 8))
    im84 = ImageNda(Size.new(8, 4))
    im66 = ImageNda(Size.new(6, 6), color=RED)
    im44 = ImageNda(Size.new(4, 4), color=RED)

    resize_to_box(im66, im48)
    resize_to_box(im66, im84)
    r1 = im48.roi(Rect.new(0, 2, 4, 4))
    r2 = im84.roi(Rect.new(2, 0, 4, 4))
    assert r1 == im44
    assert r2 == im44

    r1.set_to(BLACK)
    r2.set_to(BLACK)
    assert im48 == ImageNda(Size.new(4, 8))
    assert im84 == ImageNda(Size.new(8, 4))


def test_combine() -> None:
    # 测试相同尺寸的
    size = Size.new(32, 24)
    ims1 = [ImageNda(size, color=c) for c in COLORS7]
    dst = tile(ims1)
    # trace_image(dst)
    ims2 = dst.to_tiles(len(ims1), 1)
    for im1, im2 in zip(ims1, ims2, strict=False):
        assert im1 == im2
    # TODO: 测试不同尺寸的


def test_to_gray() -> None:
    c3 = ImageNda(SIZE, color=(1, 1, 1))
    c1 = to_gray(c3)
    assert c1 == c3.channel_at(0)


def test_merge() -> None:
    channels = [ImageNda(SIZE, channel=1, color=255)] * 3
    bgr = ImageNda(SIZE, color=WHITE)
    assert merge(channels) == bgr


def test_alpha_blend() -> None:
    im1 = ImageNda(SIZE, color=(1, 1, 1))
    im2 = ImageNda(SIZE, color=(2, 2, 2))
    im3 = ImageNda(SIZE, color=(3, 3, 3))

    m = ImageNda(SIZE, color=0, channel=1)
    im = im3.clone()
    alpha_blend(im1, im, m)
    assert im == im3

    m = ImageNda(SIZE, color=255, channel=1)
    im = im3.clone()
    alpha_blend(im1, im, m)
    assert im == im1

    m = ImageNda(SIZE, color=127, channel=1)
    im = im3.clone()
    alpha_blend(im1, im, m)
    assert im == im2


def show_get_roi_image() -> None:
    im = ImageNda(SIZE_VGA, color=RED)
    region = [Point(), Point.new(100, 300), Point.new(300, 100)]
    im2 = get_roi_image(im, region)
    trace_image(im2)


def test_threshold() -> None:
    data = np.array([[0, 1, 2]]).astype(np.uint8)
    src = ImageNda(data=data)
    assert src.channel_num() == 1
    assert src.size() == Size.new(3, 1)

    data2 = np.array([[0, 0, 255]]).astype(np.uint8)
    dst = threshold(src, 1)
    assert dst == ImageNda(data=data2)

    data1 = np.array([[0, 255, 0]]).astype(np.uint8)
    dst = threshold_range(src, (0, 1))  # 0 < x <= 1
    assert dst == ImageNda(data=data1)


def test_laplacian() -> None:
    a = np.array(
        [
            [0, 255, 127, 0],
            [0, 255, 127, 0],
            [0, 255, 127, 0],
            [0, 255, 127, 0],
        ]
    ).astype(np.uint8)
    print(a.shape, a.dtype, a)
    lap = cv2.Laplacian(a, cv2.CV_8U)
    print(lap.shape, lap.dtype, lap)

    # calc_show_hist(ImageNda(data=lap), 16)


if __name__ == "__main__":
    test_resize()
