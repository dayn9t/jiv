#!/usr/bin/env python3
"""图片转视频工具."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import cv2
import typer
from loguru import logger

from jvi.geo.size2d import size_parse
from jvi.image.image_nda import ImageNda

app = typer.Typer(help="图片转视频工具")


@app.command()
def main(
    src_dir: Annotated[Path, typer.Argument(help="来源图片所在目录")],
    dst_file: Annotated[Path, typer.Argument(help="目的视频文件")],
    pattern: Annotated[
        str, typer.Option("--pattern", "-p", help="图片文件模式")
    ] = "*.jpg",
    size: Annotated[
        str, typer.Option("--size", "-s", help="输出视频尺寸, 如 HD 或 1280x720")
    ] = "HD",
    fps: Annotated[float, typer.Option("--fps", "-f", help="视频帧率")] = 5.0,
    repeat: Annotated[int, typer.Option("--repeat", "-r", help="每帧重复次数")] = 1,
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """将 src_dir 下图片合成为视频 dst_file."""
    out_size = size_parse(size)
    assert out_size is not None

    fourcc_tab = {
        ".mp4": "mp4v",
        ".mjpg": "mjpg",
        ".webp": "webp",
    }  # require libwebp-dev
    fourcc = fourcc_tab.get(dst_file.suffix)
    if not fourcc:
        logger.error("不支持的文件格式: {}", dst_file.suffix)
        raise typer.Exit(1)
    # cv2 stub 未导出 VideoWriter_fourcc, 通过 getattr 取得.
    fourcc = getattr(cv2, "VideoWriter_fourcc")(*fourcc)  # noqa: B009
    writer = cv2.VideoWriter(str(dst_file), fourcc, fps, out_size.to_tuple_int())

    files = sorted(src_dir.rglob(pattern))
    logger.info("源图片目录：{}", src_dir)

    dst_img = None
    ok = 0
    err = 0
    for i, f in enumerate(files):
        src_img = ImageNda.load(str(f))  # BGR
        if src_img is None:
            err += 1
            logger.error("{} {} ERROR", i, f.name)
            continue
        ok += 1
        if verbose:
            logger.info("{} {} OK", i, f.name)

        dst_img = cv2.resize(src_img.data(), out_size.to_tuple_int(), dst_img)
        for _ in range(repeat):
            writer.write(dst_img)

    logger.info("压缩帧数：({}/{})", ok, ok + err)


if __name__ == "__main__":
    app()
