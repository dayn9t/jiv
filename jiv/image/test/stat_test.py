from pathlib import Path

from jiv.drawing.color import RED
from jiv.geo.size2d import Size
from jiv.image.proc import to_gray
from jiv.image.stat import *
from jiv.image.trace import trace_image


def test_value_map() -> None:
    folder = '/data/site-e/clearness/dates/2021-08-10/0'
    file = '2021-08-10_0001.jpg'
    im0 = ImageNda.load(Path(folder, file))
    trace_image(im0)
    im1 = to_gray(im0)
    trace_image(im1)

    value_map(im1)


def test_show() -> None:
    """绘制直方图"""
    np.random.seed(10)
    data = np.random.randn(1000)

    _hist, _edge = np.histogram(data, bins=20)
    # show_hist(_hist, _edge)


def test_hue_hist() -> None:
    """色度直方图测试"""
    folder = '/data/site-e/clearness/dates/2021-08-10/0'
    file = '2021-08-10_0001.jpg'
    im0 = ImageNda.load(Path(folder, file))
    assert im0.size() == Size(224, 224)
    bins = 32
    hist, edge = hue_hist(im0, bins)
    assert hist.shape == (bins,)
    assert edge.shape == (bins + 1,)
    width = edge[1] - edge[0]
    assert isclose(np.sum(hist) * width, 1)  # 积分=1, 必须乘以宽度(dx)

    # show_hist(hist, edge)


def test_dist_vector() -> None:
    """色度直方图测试"""
    im = ImageNda(Size(224, 224), color=RED)

    bins = 4
    v1 = hist_vector(im, bins)
    for a, b in zip(v1, [2 / 3, 0, 0, 1 / 3]):
        assert isclose(a, b)

    c0 = im.channel_at(0)
    v2 = hist_vector(c0, bins)
    assert (v2 == [1, 0, 0, 0]).all()
    print(v1, v2)

    def test_hsv() -> None:
        """测试 HSV 中色度变化的影响"""
        folder = '/data/site-e/clearness/dates/2021-08-10/0'
        file = '2021-08-10_0001.jpg'
        im0 = ImageNda.load(Path(folder, file))

        ims = []
        for i in range(4):
            hsv = cv2.cvtColor(im0.data(), cv2.COLOR_BGR2HSV)
            hue = hsv[..., 0]
            hue += 64 * (i + 1)

            bgr = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)
            print(hue.shape, hue.dtype)
            ims.append(ImageNda(data=bgr))
        # hue += 256 的图像应该与原始图像相等
        diff = cv2.absdiff(ims[-1].data(), im0.data())
        assert np.max(diff) <= 2  # 最大误差2

        ims.append(im0)
        ims.append(ImageNda(data=diff))
        # trace_images(ims)
