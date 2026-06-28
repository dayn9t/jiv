#!/usr/bin/env python3
"""瓦片全景查看工具."""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import typer
from jcx.text.txt_json import load_json, save_json
from loguru import logger

from jvi.drawing.color import COLORS7
from jvi.drawing.shape import grid
from jvi.geo.size2d import size_parse
from jvi.image.tile import PanoramaInfo, divide_sparse
from jvi.image.trace import trace_image

app = typer.Typer(help="瓦片全景查看工具")


@app.command()
def main(
    panorama: Annotated[Path, typer.Argument(help="匹配全景文件")],
    no_background: Annotated[
        bool, typer.Option("--no-background", "-n", help="禁用背景图片")
    ] = False,
    divide_size: Annotated[
        str | None, typer.Option("--divide-size", "-d", help="切分尺寸, 如 4x4")
    ] = None,
    output: Annotated[
        Path | None, typer.Option("--output", "-o", help="图输出文件/目录")
    ] = None,
    grid_thickness: Annotated[
        int | None, typer.Option("--grid-thickness", "-g", help="绘制网格的线宽")
    ] = None,
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """加载 panorama 全景信息并查看/导出瓦片图."""
    _ = verbose
    # FIXME: PanoramaInfo 为 dataclass 非 pydantic BaseModel, jcx load_json 的泛型
    # 约束 [BMT: BaseModel] 无法接受它; 运行时靠 msgspec 解析 dataclass 仍可工作.
    # 此 ignore 为跨库 dataclass/pydantic 边界的静态约束限制, 非类型放水.
    pano_info = load_json(panorama, PanoramaInfo).unwrap()  # type: ignore[type-var]
    assert pano_info, "瓦片全景信息加载失败"

    img_pano = pano_info.load_tiles(no_background)
    logger.info("pano shape: {}", img_pano.shape())
    if grid_thickness:
        grid(img_pano, pano_info.tile_size(), colors=COLORS7, thickness=grid_thickness)
    trace_image(img_pano)

    if output:
        logger.info("图片保存为：{}", output)
        img_pano.save(output)
        if divide_size:
            size = size_parse(divide_size)
            assert size is not None
            out_dir = Path(output.stem)
            sparse_info = divide_sparse(
                img_pano,
                pano_info.tiles,
                out_dir,
                int(size.width),
                int(size.height),
            )
            sparse_info = PanoramaInfo(
                size=sparse_info.size,
                background=str(output),
                tiles=sparse_info.tiles,
            )
            out_file = out_dir.with_suffix(".json")
            logger.info("稀疏全景信息保存到：{}", out_file)
            save_json(sparse_info, out_file)


if __name__ == "__main__":
    app()
