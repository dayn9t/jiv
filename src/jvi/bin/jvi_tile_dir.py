#!/usr/bin/env python3
"""目录图片瓦片平铺工具."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from jcx.text.txt_json import save_json
from loguru import logger

from jvi.image.tile import panorama_from_dir

app = typer.Typer(help="目录图片瓦片平铺工具")


@app.command()
def main(
    src_dir: Annotated[Path, typer.Argument(help="来源图片目录")],
    cols: Annotated[int, typer.Option("--cols", "-c", help="瓦片列数")],
    rows: Annotated[int | None, typer.Option("--rows", "-r", help="瓦片行数")] = None,
    panorama: Annotated[
        Path | None, typer.Option("--panorama", "-p", help="匹配全景输出文件")
    ] = None,
    ext: Annotated[
        str, typer.Option("--ext", "-e", help="来源图片文件扩展名")
    ] = ".png",
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """将 src_dir 下图片平铺为全景匹配信息(JSON)."""
    out = panorama or src_dir.with_suffix(".json")
    logger.info("匹配信息输出到：{}", out)

    info = panorama_from_dir(
        src_dir, cols=cols, rows=rows or 0, ext=ext, verbose=verbose
    )
    save_json(info, out)


if __name__ == "__main__":
    app()
