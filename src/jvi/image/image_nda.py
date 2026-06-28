from __future__ import annotations

from typing import Any, Final, Self, cast

import cv2
import numpy as np
from jcx.sys import fs
from jcx.sys.fs import StrPath
from loguru import logger
from PIL import Image as ImagePIL
from rustshed import Err, Ok, Result

from jvi.drawing.color import Color
from jvi.geo.rectangle import Rect
from jvi.geo.size2d import Size
from jvi.image.image import *
from jvi.number import Real

# cv2 接受的图像 ndarray 类型 (整数或浮点 dtype), 对齐 cv2 存根 MatLike.
type NdImageData = np.ndarray[
    tuple[int, ...], np.dtype[np.integer[Any] | np.floating[Any]]
]

type_map: Final = {
    DType.U8: np.uint8,
    DType.U16: np.uint16,
    DType.U32: np.uint32,
    DType.U64: np.uint64,
    DType.I8: np.int8,
    DType.I16: np.int16,
    DType.I32: np.int32,
    DType.I64: np.int64,
    DType.F16: np.float16,
    DType.F32: np.float32,
    DType.F64: np.float64,
}

name_map: Final = {
    "uint8": DType.U8,
    "uint16": DType.U16,
    "uint32": DType.U32,
    "uint64": DType.U64,
    "int8": DType.I8,
    "int16": DType.I16,
    "int32": DType.I32,
    "int64": DType.I64,
    "float16": DType.F16,
    "float32": DType.F32,
    "float64": DType.F64,
}


class ImageNda(Image):
    """图片: 由numpy.ndarray实现"""

    _data: NdImageData

    @classmethod
    def new_as(
        cls,
        image: Image,
        size: Size | None = None,
        channel: int = 0,
        dtype: DType | None = None,
        color: ImageColor | None = None,
    ) -> Self:
        """创建图片，缺省参数与指定图片相同"""
        s = size or image.size()
        c = channel or image.channel_num()
        t = dtype or image.dtype()
        return cls(shape=(int(s.height), int(s.width), c), dtype=t, color=color)

    @classmethod
    def try_load(cls, path: StrPath, flag: int = -1) -> Result[Self, str]:
        """尝试加载图片"""
        data = cv2.imread(str(path), flag)
        if data is None:
            return Err(f"Load image fail: {path}")
        return Ok(cls(data=data))

    @classmethod
    def load(cls, path: StrPath, flag: int = -1) -> Self:
        """加载图片, 失败抛出异常"""
        return cls.try_load(path, flag).unwrap()

    def save(self, path: StrPath) -> bool:
        """保存图片"""
        fs.make_parents(path)
        r = cv2.imwrite(str(path), self._data)
        assert isinstance(r, bool)
        return r

    def __init__(
        self,
        size: Size = Size.zero(),
        channel: int = 3,
        shape: tuple[int, ...] | None = None,
        dtype: DType = DType.U8,
        data: np.ndarray | None = None,
        color: ImageColor | None = None,
    ) -> None:
        """构造图像"""
        if data is not None:
            assert isinstance(data, np.ndarray)
            self._data = data
        else:
            assert bool(size) ^ (shape is not None)
            if size:
                if channel == 1:
                    shape = size.to_shape()
                else:
                    shape = size.to_shape3d_i(channel)
            dtype1 = type_map.get(dtype)
            assert dtype1 is not None
            assert shape
            self._data = np.zeros(shape, dtype=dtype1)
        # assert len(self._data.shape) == 3 # 单通道图片为2?
        assert self.dtype() is not None
        if color is not None:
            self.set_to(color)

    def __bool__(self) -> bool:
        """判断图像是否有效"""
        return self._data is not None

    def size(self) -> Size:
        """获取图像尺寸"""
        return Size.new(self._data.shape[1], self._data.shape[0])

    def channel_num(self) -> int:
        """获取通道数"""
        return self._data.shape[2] if len(self.shape()) > 2 else 1

    def channel_at(self, idx: int) -> Self:
        """获取图像指定通道"""
        return self.__class__(data=self._data[..., idx])

    def channels(self) -> list[Self]:
        """获取图像所有通道"""
        return [self.channel_at(i) for i in range(self.channel_num())]

    def shape(self) -> ImageShape:
        """获取图像形状"""
        # ndarray.shape 存根为 tuple[int, ...], 实际为 2D/3D, cast 对齐 ImageShape.
        return cast("ImageShape", self._data.shape)

    def dtype(self) -> DType:
        """获取数据类型"""
        r = name_map.get(self._data.dtype.name)
        assert r is not None
        return r

    def clone(self) -> Self:
        """克隆图片对象"""
        return self.__class__(data=self._data.copy())

    def copy_to(self, other: Self) -> None:
        """复制数据到目标图像"""
        other.data()[:] = self._data

    def convert_to(self, other: Self) -> None:
        raise NotImplementedError

    def set_to(self, color: ImageColor) -> None:
        """设置颜色"""
        if isinstance(color, Color):
            color = color.bgr()

        if isinstance(color, int | float):
            assert self.channel_num() == 1
        else:
            assert len(color) == self.channel_num()
        self._data[:] = color

    def roi(self, rect: Rect) -> Self:
        """获取感兴趣区域"""
        rect = rect.clone()
        if rect.is_normalized():
            rect = rect.absolutize(self.size())
        rect.round_me()
        a, b = rect.ltrb()
        return self.__class__(data=self._data[int(a.y) : int(b.y), int(a.x) : int(b.x)])

    def data(self) -> NdImageData:
        """获取数据"""
        return self._data

    def __eq__(self, other: object) -> bool:
        """判断是否相等"""
        if not isinstance(other, ImageNda):
            return False
        return bool((self.data() == other.data()).all())

    def to_tiles(self, cols: int, rows: int) -> list[Self]:
        """图像切成块, 各个块与原图像共享数据"""
        rects = Rect.from_size(self.size()).to_tiles(cols, rows)
        return [self.roi(r) for r in rects]


type ImageNdas = list[ImageNda]
"""图像数组"""


def new_gray(size: Size, color: Real = 0, dtype: DType = DType.U8) -> ImageNda:
    """产生一个灰度图"""
    return ImageNda(size, 1, dtype=dtype, color=color)


def is_image(f: StrPath) -> bool:
    """判断文件是否是图片"""
    r = ImageNda.try_load(f)
    match r:
        case Err(_s):
            return False
    return True


def correct_image(f: StrPath) -> bool:
    """更正图片文件错误(CRC), FIXME: 好像没用"""
    r = ImageNda.try_load(f)
    match r:
        case Err(_s):
            image = ImagePIL.open(f)
            image.save(f)
            logger.info(f"Correct image: {f}")
            return False
    return True
