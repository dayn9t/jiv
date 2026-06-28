#!/usr/bin/env python3
"""视频转图片工具 (交互式: 空格抓帧)."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import arrow
import cv2
import typer
from arrow import Arrow
from jcx.sys.fs import make_parents, time_to_file
from jcx.ui.key import Key
from numpy import ndarray

from jvi.geo.point2d import Point
from jvi.geo.size2d import Size, size_parse
from jvi.gui.video_viewer import VideoViewer

TITLE = "video2image"


class ImageCapture(VideoViewer):
    """图片抓取."""

    def __init__(
        self,
        url: str,
        dst_dir: Path,
        size: Size = Size(),
        start_time: Arrow | None = None,
    ) -> None:
        super().__init__(url, TITLE, size)
        self.__dst_dir = dst_dir
        self.__start_time = start_time if start_time is not None else arrow.now()

    def on_key(self, key: int) -> int:
        """按键响应."""
        if key == Key.BLANK:
            self.__save_image()
        else:
            return super().on_key(key)
        return 0

    def on_draw(self, canvas: ndarray, pos: Point) -> None:
        """设置窗口重绘事件响应."""

    def __save_image(self) -> None:
        """保存图片."""
        image = self.image_at(self._index)
        if image is None:
            print("[ERROR] image is none")
            return

        interval = self._index * 1000000 / 25
        time = self.__start_time.shift(microseconds=interval)
        file = self.__dst_dir / time_to_file(time, ".jpg")
        make_parents(file)
        cv2.imwrite(str(file), image)
        print("save to:", file)


app = typer.Typer(help="视频转图片工具")


@app.command()
def main(
    src_url: Annotated[Path, typer.Argument(help="来源视频URL")],
    dst_dir: Annotated[Path, typer.Argument(help="目的图片所在目录")],
    size: Annotated[
        str, typer.Option("--size", "-s", help="显示尺寸, 如 HD 或 1280x720")
    ] = "HD",
) -> None:
    """打开 src_url 视频, 空格键抓取当前帧到 dst_dir."""
    out_size = size_parse(size)
    win = ImageCapture(str(src_url), dst_dir, size=out_size)
    if not win.is_opened():
        print("[ERROR] cannot open url:", src_url)
    print("frame count:", win.image_count())
    print("video size:", win.image_size())

    win.run()


if __name__ == "__main__":
    app()
