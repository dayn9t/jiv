#!/usr/bin/env python3
"""批量视频转码工具 (ffmpeg 封装)."""

from __future__ import annotations

import subprocess
from pathlib import Path
from typing import Annotated

import typer
from jcx.sys import fs
from loguru import logger

app = typer.Typer(help="批量视频转码工具")


@app.command()
def main(
    src_dir: Annotated[Path, typer.Argument(help="文件来源目录")],
    dst_dir: Annotated[Path, typer.Argument(help="文件目标目录")],
    src_ext: Annotated[
        str, typer.Option("--src-ext", "-e", help="来源视频文件扩展名")
    ] = ".mp4",
    dst_ext: Annotated[
        str, typer.Option("--dst-ext", "-d", help="目标视频文件扩展名")
    ] = ".mp4",
    vcodec: Annotated[
        str, typer.Option("--vcodec", "-V", help="视频编码: h264/h265")
    ] = "h264",
    acodec: Annotated[
        str | None, typer.Option("--acodec", "-a", help="音频编码")
    ] = None,
    subtitle_ext: Annotated[
        str, typer.Option("--subtitle-ext", "-s", help="字幕文件扩展名")
    ] = ".srt",
    crop: Annotated[
        str | None, typer.Option("--crop", help="裁切尺寸, 如 960:720")
    ] = None,
    ffmpeg_bin: Annotated[
        str, typer.Option("--ffmpeg", help="ffmpeg 可执行文件")
    ] = "ffmpeg",
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """批量转码 src_dir 下视频到 dst_dir."""
    _ = verbose
    files = fs.files_in(src_dir, src_ext)
    logger.info("src files: {}", len(files))

    vcodec_opts = {"h264": ["-c:v", "h264_nvenc"], "h265": ["-vcodec", "hevc"]}
    vcodec_opt = vcodec_opts[vcodec]

    for i, src in enumerate(files):
        logger.info("#{} {} ...", i + 1, src)
        sub = src.with_suffix(subtitle_ext)
        dst = dst_dir / (src.stem + dst_ext)
        if dst.is_file():
            logger.info("  SKIP: {}", dst)
            continue
        args = ["-i", str(src)]
        if sub.is_file():
            args.extend(["-i", str(sub)])
        if crop:
            args.extend(["-vf", f"crop={crop}"])
        args.extend(vcodec_opt)
        if acodec:
            args.extend(["-acodec", acodec])
        args.append(str(dst))
        subprocess.run([ffmpeg_bin, *args], check=True)


if __name__ == "__main__":
    app()
