"""align_round / align_down 行为单测.

锁定自 jcx.m.number 还原的原算法 (ceil-align / 浮点截断), 防止再次被静默替换.
覆盖正数 / 负数 / 边界.
"""

import pytest

from jvi.number import align_down, align_round


class TestAlignRound:
    """align_round = 向上对齐 (ceil-align): int(n + align/2) // align * align."""

    @pytest.mark.parametrize(
        ("value", "align", "expected"),
        [
            (5, 2, 6),
            (10, 4, 12),
            (0, 8, 0),
            (1, 8, 0),
            (4, 8, 8),
            (7, 8, 8),
            (8, 8, 8),
            (9, 8, 8),
            (16, 16, 16),
        ],
    )
    def test_positive(self, value: float, align: int, expected: int) -> None:
        assert align_round(value, align) == expected

    def test_float_input(self) -> None:
        # 5.9 对齐 8: int(5.9 + 4) // 8 * 8 = 9 // 8 * 8 = 8
        assert align_round(5.9, 8) == 8
        # 4.1 对齐 8: int(4.1 + 4) // 8 * 8 = 8 // 8 * 8 = 8
        assert align_round(4.1, 8) == 8

    def test_negative(self) -> None:
        # -1 对齐 8: int(-1 + 4) // 8 * 8 = 3 // 8 * 8 = 0
        assert align_round(-1, 8) == 0
        # -5 对齐 8: int(-5 + 4) // 8 * 8 = -1 // 8 * 8 = -8
        assert align_round(-5, 8) == -8

    def test_real_alias_signatures(self) -> None:
        """调用方传入 int 与 float 均应工作 (point2d 传 float, align 传 int)."""
        assert align_round(5.0, 2) == 6
        assert align_round(5, 2) == 6


class TestAlignDown:
    """align_down = int(a / b) * b (浮点截断, 正数 floor)."""

    @pytest.mark.parametrize(
        ("value", "align", "expected"),
        [
            (5, 2, 4),
            (10, 4, 8),
            (0, 8, 0),
            (1, 8, 0),
            (7, 8, 0),
            (8, 8, 8),
            (15, 8, 8),
            (16, 8, 16),
            (100, 32, 96),
        ],
    )
    def test_positive(self, value: int, align: int, expected: int) -> None:
        assert align_down(value, align) == expected

    def test_float_truncation(self) -> None:
        # int(7.9 / 8) * 8 = 0 * 8 = 0
        assert align_down(7.9, 8) == 0
        # int(8.5 / 8) * 8 = 1 * 8 = 8
        assert align_down(8.5, 8) == 8

    def test_negative(self) -> None:
        # int(-1 / 8) * 8 = 0 * 8 = 0  (浮点截断向零)
        assert align_down(-1, 8) == 0
        # int(-9 / 8) * 8 = -1 * 8 = -8
        assert align_down(-9, 8) == -8
