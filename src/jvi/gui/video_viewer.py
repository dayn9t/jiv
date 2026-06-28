from __future__ import annotations

import cv2
from loguru import logger

from jvi.geo.point2d import Point
from jvi.geo.size2d import Size
from jvi.gui.image_viewer import ImageViewer
from jvi.image.image_nda import ImageNda


class VideoViewer(ImageViewer):
    """视频查看窗口"""

    def __init__(self, url: str, title: str, size: Size = Size()) -> None:
        super().__init__(title, size)  # REMARK：用URL可能因为汉字等字符报错
        self.__frames: dict[int, ImageNda] = {}
        self.__capture = cv2.VideoCapture(str(url))

        w = int(self.__capture.get(cv2.CAP_PROP_FRAME_WIDTH))
        h = int(self.__capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
        self.__image_size = Size.new(w, h)

        assert self.image_count() > 0
        self.change_background()

    def is_opened(self) -> bool:
        """判定是否成功打开"""
        return self.__capture.isOpened()

    def image_size(self) -> Size:
        """获取视频图片尺寸"""
        return self.__image_size

    def on_draw(self, canvas: ImageNda, pos: Point) -> None:
        """设置窗口重绘事件响应"""
        # self.record().draw_on(canvas, pos)

    def image_at(self, index: int) -> ImageNda:
        """获取指定索引的图片"""
        logger.info("index: {}", index)

        frame = self.__frames.get(index)
        if frame is None:
            pos = int(self.__capture.get(cv2.CAP_PROP_POS_FRAMES))
            assert pos <= index
            while pos <= index:
                ok, raw = self.__capture.read()
                if not ok:
                    break
                self.__frames[pos] = ImageNda(data=raw)
                pos += 1
            frame = self.__frames.get(index)

        assert frame is not None
        return frame

    def image_count(self) -> int:
        """获取图片总数，注意：实际帧数可能该值"""
        return int(self.__capture.get(cv2.CAP_PROP_FRAME_COUNT))
