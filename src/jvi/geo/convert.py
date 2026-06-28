from __future__ import annotations

from collections.abc import Iterable

from rustshed import Err, Ok, Result

from jvi.geo.point2d import Point, Points
from jvi.geo.size2d import Size


def to_point(p: Point | Size | list[float] | tuple[float, float]) -> Result[Point, str]:
    """类型转换成Point，接受类型"""
    if isinstance(p, Point):
        return Ok(p)
    if isinstance(p, Size):
        return Ok(Point.new(p.width, p.height))
    if (isinstance(p, list) or isinstance(p, tuple)) and len(p) == 2:
        return Ok(Point.new(p[0], p[1]))
    return Err(f"[ERR] type {type(p)} cannot convert to Point")


def to_points(
    points: Iterable[Point | Size | list[float] | tuple[float, float]],
) -> Result[Points, str]:
    """转换成点集, 非可迭代对象返回 Err"""
    if not isinstance(points, Iterable):
        return Err(f"[ERR] type {type(points)} is not iterable")
    ps: Points = []
    for p in points:
        r = to_point(p)
        if r.is_err():
            return Err(r.unwrap_err())
        ps.append(r.unwrap())
    return Ok(ps)


def to_size(s: Size | Point | list[float] | tuple[float, float]) -> Result[Size, str]:
    """类型转换成Point，接受类型"""
    if isinstance(s, Size):
        return Ok(s)
    if isinstance(s, Point):
        return Ok(Size.new(s.x, s.y))
    if (isinstance(s, list) or isinstance(s, tuple)) and len(s) == 2:
        return Ok(Size.new(s[0], s[1]))
    return Err(f"[ERR] type {type(s)} cannot convert to Size")
