#!/usr/bin/env python3
"""图片超分辨率工具.

不适合同 resize 工具合并: 分辨率受模型限制, 仅支持 2/3/4 倍.
"""

from __future__ import annotations

from pathlib import Path
from typing import Annotated

import cv2
import typer
from jcx.sys.fs import files_in, real_exe_path
from loguru import logger

from jvi.image.image_nda import ImageNda

app = typer.Typer(help="图片超分辨率工具")


def resize_file(
    model: cv2.dnn_superres.DnnSuperResImpl,
    src: Path,
    dst: Path,
    scale: int,
    verbose: bool,
) -> None:
    """对单张图片做超分辨率重建并保存."""
    img_src = ImageNda.load(str(src))
    if img_src is None:
        logger.error("load image fail: {}", src)
        return
    logger.info("upsample source image ...")
    img_dst = model.upsample(img_src.data())
    logger.info("imwrite image to: {}", dst)
    cv2.imwrite(str(dst), img_dst)

    if verbose:
        img_linear = cv2.resize(
            img_src.data(), None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR
        )
        img_bicubic = cv2.resize(
            img_src.data(), None, fx=scale, fy=scale, interpolation=cv2.INTER_CUBIC
        )

        cv2.imshow("img_src", img_src.data())
        cv2.imshow("img_dst", img_dst)
        cv2.imshow("img_linear", img_linear)
        cv2.imshow("img_bicubic", img_bicubic)
        cv2.waitKey(0)


@app.command()
def main(
    src: Annotated[Path, typer.Argument(help="来源图片文件/目录")],
    dst: Annotated[Path, typer.Argument(help="目的图片文件/目录")],
    scale: Annotated[int, typer.Option("--scale", "-s", help="放大倍数: 2,3,4")] = 2,
    ext: Annotated[
        str | None, typer.Option("--ext", "-e", help="目录内待转换文件扩展名")
    ] = None,
    algorithm: Annotated[
        str, typer.Option("--algorithm", "-a", help="放缩算法")
    ] = "edsr",
    verbose: Annotated[
        bool, typer.Option("--verbose", "-v", help="显示详细信息")
    ] = False,
) -> None:
    """对 src (文件或目录) 做 scale 倍超分辨率重建."""
    model_dir = real_exe_path().parent.parent / "model/superres"
    models = {2: "EDSR_x2.pb", 3: "EDSR_x3.pb", 4: "EDSR_x4.pb"}

    if scale not in models:
        logger.error("无效放大倍数: {}", scale)
        raise typer.Exit(2)

    # cv2 stub 未导出 DnnSuperResImpl_create, 通过 getattr 取得.
    model = getattr(cv2.dnn_superres, "DnnSuperResImpl_create")()  # noqa: B009
    model_file = model_dir / models[scale]
    logger.info("load model: {}", model_file)
    model.readModel(str(model_file))
    model.setModel(algorithm, scale)

    if ext:
        for s in files_in(src, ext):
            resize_file(model, s, dst / s.name, scale, verbose)
    else:
        resize_file(model, src, dst, scale, verbose)

    cv2.destroyAllWindows()


if __name__ == "__main__":
    app()
