from pathlib import Path
from typing import Final

from jvi.geo.size2d import Size

ASSETS_DIR: Final = Path(__file__).resolve().parent.parent / "assets"

VIDEO_PATH: Final = ASSETS_DIR / "video"
BLACK_FLOWER_PATH: Final = ASSETS_DIR / "black_flower.jpg"
LENA_PATH: Final = ASSETS_DIR / "lena.jpg"
LENA_SIZE: Final = Size(width=240, height=224)


from datetime import datetime

from pydantic import BaseModel, Field


class DemoModel(BaseModel):
    ts: datetime = Field(default_factory=list)


if __name__ == "__main__":
    print(DemoModel().ts)
