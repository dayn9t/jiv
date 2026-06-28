from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Generic, Protocol, TypeVar

from jcx.sys.fs import StrPath
from rustshed import Null, Option

from jvi.geo.point2d import Point
from jvi.geo.size2d import SIZE_HD, Size
from jvi.gui.image_viewer import ImageViewer
from jvi.image.image_nda import ImageNda


class PImageEntry(Protocol):
    """图片信息"""

    def get_image(self) -> ImageNda:
        """获取图片"""

    def image_file(self) -> Path | None:
        """获取图片路径"""

    def draw_on(self, canvas: ImageNda, pos: Point) -> None:
        """把图片信息绘制在画板上"""


type ImageEntries = Sequence[PImageEntry]
"""图片信息集合"""

IE = TypeVar("IE", bound="PImageEntry")


class RecordViewer(ImageViewer, Generic[IE]):
    """记录图片查看窗口"""

    def __init__(self, title: str, size: Size = SIZE_HD) -> None:
        super().__init__(title, size)
        self._records: list[IE] = []

    def on_draw(self, canvas: ImageNda, pos: Point) -> None:
        """设置窗口重绘事件响应"""
        self.record().draw_on(canvas, pos)

    def image_at(self, index: int) -> ImageNda:
        """获取指定索引的图片"""
        return self._records[index].get_image()

    def cur_image_file(self) -> Path | None:
        return self._records[self._index].image_file()

    def cur_image_file_unwrap(self) -> Path:
        r = self.cur_image_file()
        assert r is not None
        return r

    def image_count(self) -> int:
        """获取图片总数"""
        return len(self._records)

    def set_records(self, records: list[IE]) -> None:
        """设置记录"""
        # self._records = sorted(records)
        self._records = records
        if self._records:
            self.change_background()

    def record(self) -> IE:
        """获取当前记录"""
        return self._records[self._index]


@dataclass(frozen=True, slots=True)
class FileRecord(PImageEntry):
    """文件记录"""

    path: Path
    """图片路径"""
    image: Option[ImageNda] = Null
    """图片对象, 内存中的图片数据"""

    def get_image(self) -> ImageNda:
        """加载图片"""
        return ImageNda.load(self.path)

    def image_file(self) -> Path:
        """获取图片路径"""
        return self.path

    def draw_on(self, canvas: ImageNda, _pos: Point) -> None:
        """把记录绘制在画板上"""
        # label = self.path.name
        # draw_boxf(canvas, Rect(0.25, 0.25, 0.5, 0.5), GREEN, label, 3)


type FileRecords = list[FileRecord]
"""文件记录列表"""


def load_dir_records(src_dir: StrPath) -> FileRecords:
    """加载目录下的图片信息记录"""
    src_dir = Path(src_dir)
    # print(src_dir)
    files = sorted(src_dir.rglob("*.jpg"))

    return [FileRecord(f) for f in files]
