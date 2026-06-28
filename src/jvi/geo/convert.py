from __future__ import annotations

from collections.abc import Iterable

from rustshed import Err, Ok, Result

from jvi.geo.point2d import Point, Points
from jvi.geo.size2d import Size


def to_point(p: Point | Size | list | tuple) -> Result[Point, str]:
    """类型转换成Point，接受类型"""
    if isinstance(p, Point):
        return Ok(p)
    if isinstance(p, Size):
        return Ok(Point.new(p.width, p.height))
    if (isinstance(p, list) or isinstance(p, tuple)) and len(p) == 2:
        return Ok(Point.new(p[0], p[1]))
    return Err(f"[ERR] type {type(p)} cannot convert to Point")


def to_points(points: Iterable) -> Result[Points, str]:
    """转换成点集"""
    if not isinstance(points, Iterable):
        return Err(f"[ERR] type {type(points)} is not iterable")
    ps = []
    for p in points:
        p = to_point(p)
        if p.is_err():
            return p
        ps.append(p.unwrap())
    return Ok(ps)


def to_size(s: Size | Point | list | tuple) -> Result[Size, str]:
    """类型转换成Point，接受类型"""
    if isinstance(s, Size):
        return Ok(s)
    if isinstance(s, Point):
        return Ok(Size.new(s.x, s.y))
    if (isinstance(s, list) or isinstance(s, tuple)) and len(s) == 2:
        return Ok(Size.new(s[0], s[1]))
    return Err(f"[ERR] type {type(s)} cannot convert to Size")
