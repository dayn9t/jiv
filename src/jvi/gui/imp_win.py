from __future__ import annotations

import cv2
from jcx.ui.key import Key
from loguru import logger

from jvi.drawing.color import RED, YOLO_GRAY
from jvi.drawing.shape import polylines
from jvi.geo.point2d import Point, Points
from jvi.geo.size2d import SIZE_HD, Size
from jvi.gui.image_win import ImageWin
from jvi.image.image_nda import ImageNda


class ImpWin(ImageWin):
    """图像处理窗口"""

    def __init__(self, title: str, size: Size) -> None:
        super().__init__(title, size)
        self.points: Points = []

    def on_key(self, key: int) -> int:
        if key == Key.ESC or key & 0xFF == ord("q"):
            return 1
        if key == Key.BACKSPACE:
            if self.points:
                self.points.pop()
        elif key > 0:
            logger.info("key: {}", key)
        return 0

    def on_draw(self, canvas: ImageNda, _pos: Point) -> None:
        color = RED
        if self.points:
            polylines(canvas, self.points, color, 2)

    def on_left_button_down(self, p: Point, flags: int) -> None:
        # print(flags)
        self.points.append(p)
        if flags & cv2.EVENT_FLAG_CTRLKEY:
            logger.info("CTRL")
        if flags & cv2.EVENT_FLAG_ALTKEY:
            logger.info("ALT")
        if flags & cv2.EVENT_FLAG_SHIFTKEY:
            logger.info("SHIFT")
        # cv2.setWindowTitle()


def main() -> None:
    file = "./black_flower.jpg"
    image = ImageNda.load(file)
    size = SIZE_HD
    win = ImpWin(file, size)

    win.set_backcolor(YOLO_GRAY)
    win.set_background(image)
    logger.info("{}", win.size())
    win.run()


if __name__ == "__main__":
    main()
