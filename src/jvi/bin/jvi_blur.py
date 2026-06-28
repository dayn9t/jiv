#!/usr/bin/env python3
"""图片模糊工具."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import cv2
import typer
from loguru import logger

from jvi.image.image_nda import ImageNda

app = typer.Typer(help="图片模糊工具")


@app.command()
def main(
    src_dir: Annotated[Path, typer.Argument(help="来源图片目录")],
    dst_dir: Annotated[Path, typer.Argument(help="目的图片目录")],
    level: Annotated[int, typer.Argument(help="模糊级别")],
    pattern: Annotated[
        str, typer.Option("--pattern", "-p", help="图片文件模式")
    ] = "*.jpg",
    tail: Annotated[str, typer.Option("--tail", "-t", help="输出文件名后缀")] = "_b",
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """对 src_dir 下图片做 level 级模糊输出到 dst_dir."""
    files = src_dir.rglob(pattern)
    logger.info("源图片目录：{}", src_dir)

    n = 2 * level + 1  # 核大小必须为奇数
    ksize = (n, n)

    for i, f in enumerate(files):
        src = ImageNda.load(str(f))  # BGR
        if src is None:
            logger.error("{} {} ERROR", i, f.name)
            continue
        if verbose:
            logger.info("{} {} OK", i, f.name)
        dst = cv2.blur(src.data(), ksize)

        name = f.stem + tail + str(level) + f.suffix
        out = dst_dir / name
        logger.info("save to: {}", out)
        cv2.imwrite(str(out), dst)


if __name__ == "__main__":
    app()
