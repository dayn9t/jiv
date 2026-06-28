#!/usr/bin/env python3
"""图片缩放工具."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import cv2
import typer

from jvi.geo.rectangle import Rect
from jvi.geo.size2d import size_parse
from jvi.image.image_nda import ImageNda

app = typer.Typer(help="图片缩放工具")


@app.command()
def main(
    src: Annotated[Path, typer.Argument(help="来源图片")],
    dst: Annotated[Path, typer.Argument(help="目的图片")],
    crop_size: Annotated[
        str | None,
        typer.Option("--crop-size", "-c", help="目标裁切尺寸(中心裁切), 如 256x256"),
    ] = None,
    scale: Annotated[float, typer.Option("--scale", "-s", help="图片缩放比例")] = 1.0,
    interpolation: Annotated[
        int,
        typer.Option(
            "--interpolation", "-i", help="插值方法: 1=INTER_LINEAR, 2=INTER_CUBIC"
        ),
    ] = 1,
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """缩放图片 src 到 dst, 可选中心裁切到 crop_size."""
    assert interpolation in (1, 2)

    src_im = ImageNda.load(str(src), cv2.IMREAD_UNCHANGED)  # BGR
    assert src_im is not None
    dst_data = cv2.resize(
        src_im.data(), (0, 0), None, fx=scale, fy=scale, interpolation=interpolation
    )
    dst_im = ImageNda(data=dst_data)

    dst_size = dst_im.size()

    if crop_size:
        crop = size_parse(crop_size)
        assert crop is not None

        # FIXME(原逻辑): dst_size.contains(crop) 中 crop 为 Size, contains 仅接受
        # Point|Rect, 故恒为 False -> 始终走 else 分支. 保留原行为, 待修复语义.
        shape = src_im.shape()
        channels = shape[2] if len(shape) > 2 else 1
        crop_im = ImageNda(crop, channels)
        center = crop.center()
        r = Rect.from_cs(center, dst_size).round()
        roi = crop_im.roi(r)
        dst_im.copy_to(roi)
        dst_im = crop_im
        if verbose:
            cv2.imshow("crop", crop_im.data())

    if verbose:
        cv2.imshow("src", src_im.data())
        cv2.imshow("dst", dst_im.data())
        cv2.waitKey(0)

    cv2.imwrite(str(dst), dst_im.data())
    cv2.destroyAllWindows()


if __name__ == "__main__":
    app()
