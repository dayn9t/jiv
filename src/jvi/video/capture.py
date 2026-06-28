from __future__ import annotations

import types
from dataclasses import dataclass

import cv2
from jcx.sys.fs import StrPath
from rustshed import Err, Null, Ok, Option, Result, Some

from jvi.geo.size2d import Size
from jvi.image.image_nda import ImageNda
from jvi.image.proc import resize


@dataclass(frozen=True, slots=True)
class Frame:
    """视频帧数据"""

    number: int
    """帧编号"""

    position: int
    """位置(毫秒)"""

    data: ImageNda
    """图像数据"""

    def __str__(self) -> str:
        """自定义字符串表示，用于 print(frame)"""
        size = self.data.size()
        return f"Frame({self.number}, pos={self.position}, size={size.brief()})"


def _video_fps(capture: cv2.VideoCapture) -> float:
    """获取视频原始帧率"""
    if not capture.isOpened():
        raise ValueError("视频捕获器未打开")
    return float(capture.get(cv2.CAP_PROP_FPS))


def _video_size(capture: cv2.VideoCapture) -> Size:
    """获取原始视频图像尺寸

    返回:
        宽度和高度的元组 (width, height)
    """
    w = int(capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    return Size(width=w, height=h)


class Capture:
    """推向捕获器"""

    _capture: cv2.VideoCapture

    def __init__(self, path: StrPath) -> None:
        self._capture = cv2.VideoCapture(str(path))
        self._fps = _video_fps(self._capture)
        self._size = self.video_size()
        self._interval = 1000 / self._fps
        self._max_diff = self._interval / 2  # 最大允许误差值，默认等于原始帧间隔的一半
        self._next_pos: float = 0
        self._released = False

    def __enter__(self) -> Capture:
        """上下文管理器入口"""
        return self

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_val: BaseException | None,
        exc_tb: types.TracebackType | None,
    ) -> None:
        """上下文管理器退出时释放资源"""
        if not self._released:
            self._capture.release()
            self._released = True

    def is_opened(self) -> bool:
        """是否打开"""
        return self._capture.isOpened()

    def position(self) -> int:
        """获取位置(毫秒)"""
        return int(self._capture.get(cv2.CAP_PROP_POS_MSEC))

    def set_position(self, pos: int) -> Result[float, str]:
        """设置位置(毫秒)"""
        ok = self._capture.set(cv2.CAP_PROP_POS_MSEC, pos)
        if not ok:
            return Err(f"无法设置位置到 {pos} 毫秒")

        self._update_next_pos(pos)
        return Ok(self.position())

    def set_fps(self, fps: float) -> Result[float, str]:
        """设置帧率, 可能无法成功

        参数:
            fps: 帧率（每秒帧数）

        返回:
            是否设置成功
        """
        max_fps = _video_fps(self._capture)
        if fps <= 0 or fps > max_fps:
            return Err(f"帧率必须在0到{max_fps}之间")
        self._fps = fps
        self._interval = 1000 / self._fps
        return Ok(fps)

    def fps(self) -> float:
        """获取当前帧率"""
        return self._fps

    def video_fps(self) -> float:
        """获取原始视频帧率"""
        return _video_fps(self._capture)

    def size(self) -> Size:
        """获取输出图片尺寸"""
        return self._size

    def set_size(self, size: Size) -> Result[Size, str]:
        """设置输出图片尺寸"""
        if not size.positive():
            return Err(f"无效尺寸：{size}")
        self._size = size
        return Ok(size)

    def video_size(self) -> Size:
        """获取原始视频图像尺寸"""
        return _video_size(self._capture)

    def frame_number(self) -> int:
        """获取当前帧编号

        返回:
            当前帧编号（整数）,0-视频开始帧
        """
        n = self.position() / self._interval
        return round(n)

    def read_image(self) -> Option[ImageNda]:
        """获取当前帧"""
        while True:
            ok, frame = self._capture.read()
            if not ok:
                return Null
            pos = self.position()
            d = self._next_pos - pos
            if d < self._max_diff:
                self._update_next_pos(pos + self._interval - self._max_diff)
                im = ImageNda(data=frame)
                if im.size() != self._size:
                    im = resize(im, dst_size=self._size)
                return Some(im)

    def read_frame(self) -> Option[Frame]:
        """获取当前帧及其信息（位置和帧编号）

        返回:
            包含图像数据、位置和帧编号的Frame对象，如果读取失败则返回Null
        """
        image = self.read_image()
        if image.is_null():
            return Null

        # 创建并返回Frame对象
        return Some(
            Frame(
                data=image.unwrap(),
                position=self.position(),
                number=self.frame_number(),
            )
        )

    def at(self, pos: int) -> Option[ImageNda]:
        """获取指定位置(毫秒)的图像"""
        self.set_position(pos)
        return self.read_image()

    def _update_next_pos(self, pos: float) -> None:
        """更新下一个位置, 指定位置后，对齐到下一个间隔"""
        self._next_pos = (
            int((pos + self._interval - 1) / self._interval) * self._interval
        )
