from pathlib import Path

from jiv.drawing.color import COLORS7
from jiv.geo.size2d import Size
from jiv.image.image_nda import ImageNda
from jiv.image.io import save_images


def test_save_images() -> None:
    images = [ImageNda(Size(352, 288), color=c) for c in COLORS7]
    exts = ['.mp4', '.gif', '.png', '.webp']
    file = Path('/data/scratch/test_save_images')

    for ext in exts:
        file = file.with_suffix(ext)

        file.unlink(True)
        save_images(images, file, fps=0.5)
        assert file.is_file()  # vlc 不正常, 用 smplayer


def test_trace_image() -> None:
    pass
