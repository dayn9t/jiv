"""数值类型与运算原语.

jcx 重构移除了 `jcx.m.number` 模块, 这些通用数值原语本地化于此后由 jvi 独占维护.
"""

from __future__ import annotations

type Real = int | float
"""实数: 整数或浮点."""

type Real1_2D = Real | tuple[Real, Real]
"""标量或二元组 (标量在 real_2d 中广播为二元)."""


def real_2d(n: Real1_2D) -> tuple[Real, Real]:
    """归一化为二元组: 标量 -> (n, n), 二元组原样返回."""
    if isinstance(n, tuple):
        return n
    return n, n


def align_down(value: Real, alignment: Real) -> Real:
    """向下对齐到 alignment 的整数倍.

    还原自 jcx.m.number.align_down: `int(a / b) * b` (浮点截断, 正数 floor).
    """
    return int(value / alignment) * alignment


def align_round(value: Real, alignment: Real) -> Real:
    """向上对齐到 alignment 的整数倍 (ceil-align).

    还原自 jcx.m.number.align_round: `int(n + align_num / 2) // align_num * align_num`.
    """
    return int(value + alignment / 2) // alignment * alignment
