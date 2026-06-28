#!/usr/bin/env python3
"""图片嵌入(letterbox)工具."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from jcx.sys.fs import files_in

from jvi.drawing.color import YOLO_GRAY
from jvi.geo.rectangle import Rect
from jvi.geo.size2d import size_parse
from jvi.image.image_nda import ImageNda
from jvi.image.trace import trace_image

app = typer.Typer(help="图片嵌入工具")


@app.command()
def main(
    src_dir: Annotated[Path, typer.Argument(help="来源图片目录")],
    dst_dir: Annotated[Path, typer.Argument(help="目的图片目录")],
    dst_size: Annotated[
        str, typer.Option("--dst-size", "-S", help="目标尺寸, 如 256x256 或 HD")
    ] = "HD",
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """将 src_dir 下图片居中嵌入灰色画布 dst_size 输出到 dst_dir."""
    _ = verbose
    size = size_parse(dst_size)
    assert size

    files = files_in(src_dir, ".jpg")
    assert len(files)
    for src_file in files:
        src = ImageNda.load(src_file)
        assert src is not None
        dst = ImageNda(size, color=YOLO_GRAY)
        center = size.center()
        r = Rect.from_cs(center, src.size()).round()
        src.copy_to(dst.roi(r))
        dst_file = Path(dst_dir, src_file.name)
        trace_image(dst, dst_file.name)
        dst.save(dst_file)


if __name__ == "__main__":
    app()
