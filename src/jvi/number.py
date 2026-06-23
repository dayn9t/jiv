"""数值类型与运算原语.

jcx 重构移除了 `jcx.m.number` 模块, 这些通用数值原语本地化于此后由 jvi 独占维护.
"""

from typing import TypeAlias

Real: TypeAlias = int | float
"""实数: 整数或浮点."""

Real1_2D: TypeAlias = Real | tuple[Real, Real]
"""标量或二元组 (标量在 real_2d 中广播为二元)."""


def real_2d(n: Real1_2D) -> tuple[Real, Real]:
    """归一化为二元组: 标量 -> (n, n), 二元组原样返回."""
    if isinstance(n, tuple):
        return n
    return n, n


def align_down(value: Real, alignment: Real) -> Real:
    """向下对齐到 alignment 的整数倍 (floor)."""
    return value // alignment * alignment


def align_round(value: Real, alignment: Real) -> Real:
    """四舍五入对齐到 alignment 的最近整数倍."""
    return round(value / alignment) * alignment
