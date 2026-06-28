#!/usr/bin/env python3
"""瓦片图片匹配工具.

从原图中查找模板(覆盖匹配), 图片位置输出到全景图数据(JSON).
"""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from jcx.sys.fs import files_in
from jcx.text.txt_json import save_json
from loguru import logger

from jvi.geo.rectangle import Rect
from jvi.image.image_nda import ImageNda
from jvi.image.tile import PanoramaInfo, TileInfo
from jvi.image.util import ndarray_size
from jvi.match.match_template import find_template_tile

app = typer.Typer(help="瓦片图片匹配工具")


@app.command()
def main(
    src: Annotated[Path, typer.Argument(help="待匹配图片文件")],
    template: Annotated[Path, typer.Argument(help="模板图片文件/目录")],
    panorama: Annotated[
        Path | None, typer.Option("--panorama", "-p", help="匹配全景输出文件")
    ] = None,
    ext: Annotated[str, typer.Option("--ext", "-e", help="图片文件扩展名")] = ".png",
    align: Annotated[int, typer.Option("--align", "-a", help="坐标对齐")] = 8,
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """在 src 中匹配 template 瓦片, 位置写入 panorama(JSON)."""
    _ = verbose
    out = panorama or src.with_suffix(".json")

    img_src = ImageNda.load(str(src))
    assert img_src is not None

    logger.info("匹配信息输出到：{}", out)

    files = files_in(template, ext)
    pano_info = PanoramaInfo(size=ndarray_size(img_src.data()), background=str(src))

    for i, f in enumerate(files):
        logger.info("开始搜索: {}", f.name)
        img_templ = ImageNda.load(str(f))
        assert img_templ is not None
        size = ndarray_size(img_templ.data())

        pos, v = find_template_tile(img_src.data(), img_templ.data())
        pos1 = pos.align_round(align)
        msg = "" if pos == pos1 else "\talign"
        logger.info("{} {} {} {}", i, pos, v, msg)

        rect = Rect.from_ps(pos1, size)
        pano_info.tiles.append(TileInfo(file=str(f), rect=rect))

        save_json(pano_info, out)


if __name__ == "__main__":
    app()
