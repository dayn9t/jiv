from jiv.drawing.color import RED, GREEN, BLUE, YELLOW
from jiv.image.image_nda import *


def test_new() -> None:
    im = ImageNda(Size(8, 4))
    assert im.shape() == (4, 8, 3)
    assert im.channel_num() == 3

    im = ImageNda(Size(8, 4), channel=1)  # FIXME: 单通道图像 len(shape) = ?
    assert im.shape() == (4, 8)
    assert im.channel_num() == 1


def test_clone() -> None:
    im1 = ImageNda(Size(4, 3))
    im2 = im1.clone()
    assert im1 == im2
    im1.set_to(RED)
    assert im1 != im2
    # print('im1:', im1.data())


def test_channel() -> None:
    color = (0, 1, 2)
    im = ImageNda(Size(8, 4), color=color)
    channels = im.channels()

    assert im.channel_num() == len(channels)

    for i, c in enumerate(channels):
        # print('channel', type(c), c.data())
        # print('channel', type(im.channel_at(i)), im.channel_at(i).data())
        assert c == im.channel_at(i)

        c.set_to(i * 10)
        im.channel_at(i).set_to(i * 10)
        assert c == im.channel_at(i)
        # print('channel', c.shape())

    color1 = (0, 10, 20)
    im1 = ImageNda(Size(8, 4), color=color1)
    assert im == im1


def test_roi() -> None:
    im1 = ImageNda(Size(4, 4))
    im2 = im1.clone()
    rois = [
        im1.roi(Rect(0, 0, 2, 2)),
        im1.roi(Rect(2, 0, 2, 2)),
        im1.roi(Rect(0, 2, 2, 2)),
        im1.roi(Rect(2, 2, 2, 2)),
    ]

    colors4 = [RED, GREEN, BLUE, YELLOW]

    for i, roi in enumerate(rois):
        roi.set_to(colors4[i])
    assert im1 != im2

    ims = [ImageNda(Size(2, 2), color=c) for c in colors4]

    for i, roi in enumerate(rois):
        assert roi == ims[i]
