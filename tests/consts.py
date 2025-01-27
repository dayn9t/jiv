from pathlib import Path
from typing import Final

from jvi.geo.size2d import Size

ASSETS_DIR: Final = Path(__file__).resolve().parent.parent / "assets"

LENA_PATH: Final = ASSETS_DIR / "lena.jpg"
LENA_SIZE: Final = Size(width=240, height=224)
