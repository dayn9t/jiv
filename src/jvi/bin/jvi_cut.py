#!/usr/bin/env python3
"""图片切分工具."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from jcx.sys.fs import files_in, stem_append
from loguru import logger

from jvi.geo.rectangle import Rect
from jvi.geo.size2d import Size
from jvi.image.image_nda import ImageNda

app = typer.Typer(help="图片切分工具")


def cut_square(src_dir: Path, dst_dir: Path, ext: str) -> None:
    """按最短边切成正方形瓦片."""
    files = files_in(src_dir, ext)

    for src_file in files:
        src_im: ImageNda = ImageNda.load(src_file)
        src_size = src_im.size()
        side = min(src_size.width, src_size.height)
        dst_size = Size.new(side, side)
        tiles = Rect.from_size(src_size).to_tiles(size=dst_size)
        for i, r in enumerate(tiles):
            dst_im: ImageNda = src_im.roi(r)
            dst_file = dst_dir / src_file.name
            dst_file = stem_append(dst_file, f"_{i}")
            logger.info("save to: {}", dst_file)
            dst_im.save(dst_file)


@app.command()
def main(
    src_dir: Annotated[Path, typer.Argument(help="来源图片目录")],
    dst_dir: Annotated[Path, typer.Argument(help="目的图片目录")],
    ext: Annotated[str, typer.Option("--ext", "-e", help="图片文件扩展名")] = ".jpg",
    aspect: Annotated[
        float, typer.Option("--aspect", "-a", help="纵横比(保留选项)")
    ] = 1.0,
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """将 src_dir 下图片按最短边切分为正方形瓦片到 dst_dir."""
    _ = aspect, verbose  # 保留历史选项, 暂未启用
    cut_square(src_dir, dst_dir, ext)


if __name__ == "__main__":
    app()
