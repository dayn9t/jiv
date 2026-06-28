from __future__ import annotations

import cv2
import numpy as np
from loguru import logger
from numpy import uint8

from jvi.geo.point2d import Point
from jvi.geo.rectangle import Rect
from jvi.image.util import ndarray_rect, ndarray_size


def find_template(src: np.ndarray, templ: np.ndarray) -> tuple[Point, float]:
    """多通道图像模板匹配，逐像素搜索，大图难行"""
    assert src.dtype == templ.dtype
    assert src.shape[2] == templ.shape[2]  # 图像通道数一致

    src = src.astype(int)
    templ = templ.astype(int)

    ndarray_size(templ)

    h = templ.shape[0]
    w = templ.shape[1]
    h_max = src.shape[0] - h + 1
    w_max = src.shape[1] - w + 1
    var_min = float("inf")
    pos = Point.new(0, 0)
    for y in range(h_max + 1):
        logger.info("搜索行：{}", y)
        for x in range(w_max + 1):
            logger.info("搜索列：{} {}", x, var_min)
            r = Rect.new(x, y, w, h)
            roi = ndarray_rect(src, r)
            v = np.var(roi - templ)
            if v < var_min:
                var_min = v
                pos = Point.new(x, y)
    return pos, var_min


def find_template2(src: np.ndarray, templ: np.ndarray) -> tuple[Point, float]:
    """单通道图像模板匹配"""
    # src = cv2.cvtColor(src, cv2.COLOR_BGR2GRAY)
    # templ = cv2.cvtColor(templ, cv2.COLOR_BGR2GRAY)

    method = cv2.TM_SQDIFF
    result = cv2.matchTemplate(src, templ, method)

    index = np.argmin(result)
    row = index // result.shape[1]
    col = index % result.shape[1]

    return Point.new(col, row), float(result[row, col])


def find_template_tile(src: np.ndarray, templ: np.ndarray) -> tuple[Point, float]:
    """多通道图像模板匹配，基于对齐的块"""
    assert src.dtype == templ.dtype
    assert src.shape[2] == templ.shape[2]  # 图像通道数一致

    src = src.astype(int)
    templ = templ.astype(int)

    rect = Rect.from_size(ndarray_size(src))
    size = ndarray_size(templ)

    var_min = float("inf")
    pos = Point.new(0, 0)
    rects = rect.to_tiles(size=size, need_round=True)
    for r in rects:
        # print('搜索列：', r, var_min)
        roi = ndarray_rect(src, r)
        v = float(np.var(roi - templ))
        if v < var_min:
            var_min = v
            pos = r.lt()

    return pos, var_min


def find_template_test() -> None:
    img = np.ones([5, 6, 1], dtype=uint8)
    img[3, 3] = 10

    temp = np.ones([2, 2, 1], dtype=uint8)
    temp[1, 1] = 11

    logger.info("img: {}", img)
    logger.info("temp: {}", temp)

    p, v = find_template2(img, temp)
    logger.info("{} {}", p, v)


if __name__ == "__main__":
    find_template_test()
