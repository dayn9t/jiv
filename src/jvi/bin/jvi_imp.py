#!/usr/bin/env python3
"""图片信息工具 (形状 + 像素值直方图)."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from loguru import logger

from jvi.image.image_nda import ImageNda
from jvi.image.stat import value_map
from jvi.image.trace import trace_image

app = typer.Typer(help="图片信息工具")


@app.command()
def main(
    src: Annotated[Path, typer.Argument(help="来源图片")],
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """打印 src 形状并输出像素值直方图."""
    _ = verbose
    src_img = ImageNda.load(src)

    logger.info("source image shape: {}", src_img.shape())

    trace_image(src_img)
    m = value_map(src_img)
    logger.info("{} hist:", src_img)
    for v, p in m.items():
        logger.info("\t{}\t{}%", v, int(p * 100))


if __name__ == "__main__":
    app()
