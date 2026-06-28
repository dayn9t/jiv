from __future__ import annotations

from abc import abstractmethod
from enum import IntEnum
from typing import Protocol, Self

from jcx.sys.fs import StrPath

from jvi.drawing.color import Color
from jvi.geo.rectangle import Rect
from jvi.geo.size2d import Size
from jvi.number import Real

type Shape2D = tuple[int, int]
"""二维形状"""
type Shape3D = tuple[int, int, int]
"""三维形状"""

type ImageShape = Shape3D | Shape2D


class DType(IntEnum):
    """数据类型"""

    U8 = 1
    U16 = 2
    U32 = 4
    U64 = 8
    I8 = 11
    I16 = 12
    I32 = 14
    I64 = 18
    F8 = 21
    F16 = 22
    F32 = 24
    F64 = 28


type ImageColor = Real | tuple[Real, ...] | Color
"""Image可用颜色类型"""


class Image(Protocol):
    """图像抽象类"""

    def __str__(self) -> str:
        """图像描述信息"""
        s = self.size()
        name = self.__class__.__name__
        return f"{name}({s.width}x{s.height}x{self.channel_num()},{self.dtype()})"

    @abstractmethod
    def __bool__(self) -> bool:
        """判断图像是否有效"""

    @abstractmethod
    def size(self) -> Size:
        """获取图像尺寸"""

    def same_size(self, other: Self) -> bool:
        """判定尺寸相等"""
        return self.size() == other.size()

    @abstractmethod
    def channel_num(self) -> int:
        """获取图像通道数"""

    def same_channel_num(self, other: Self) -> bool:
        """判定通道数相等"""
        return self.channel_num() == other.channel_num()

    @abstractmethod
    def channel_at(self: Self, idx: int) -> Self:
        """获取图像指定通道"""

    @abstractmethod
    def channels(self) -> list[Self]:
        """获取图像所有通道"""

    @abstractmethod
    def shape(self) -> ImageShape:
        """获取图像形状: (高, 宽) 或 (高, 宽, 通道)"""
        s = self.size()
        return s.to_shape3d_i(self.channel_num())

    def same_shape(self, other: Self) -> bool:
        """判定形状相等"""
        return self.shape() == other.shape()

    @abstractmethod
    def dtype(self) -> DType:
        """获取数据类型"""

    def same_dtype(self, other: Self) -> bool:
        """判定数据类型相等"""
        return self.dtype() == other.dtype()

    def same_shape_type(self, other: Self) -> bool:
        """判定形状&类型相等"""
        return self.same_shape(other) and self.same_dtype(other)

    @abstractmethod
    def clone(self: Self) -> Self:
        """克隆图片对象"""

    @abstractmethod
    def copy_to(self, other: Self) -> None:
        """复制数据到目标图像"""

    @abstractmethod
    def convert_to(self, other: Self) -> None:
        """复制转换数据类型到目标图像"""

    @abstractmethod
    def set_to(self, color: ImageColor) -> None:
        """图像设置为指定颜色"""

    @abstractmethod
    def roi(self: Self, r: Rect) -> Self:
        """获取ndarray区域"""

    @abstractmethod
    def save(self, path: StrPath) -> bool:
        """保存图片"""
