"""PanoramaInfo / TileInfo 的 JSON 持久化回归测试.

回归来源: jvi_tile_viewer.py:46 曾用 `# type: ignore[type-var]` 掩盖 PanoramaInfo
为 dataclass (非 pydantic BaseModel) 的事实. jcx.from_json 走 pydantic_core 的
model_validate_json, dataclass 无此方法 -> AttributeError -> load_json 返回 Err ->
.unwrap() 运行时 panic. 此测试锁定 PanoramaInfo 必须可被 load_json 真正解析.
"""

from pathlib import Path

from jcx.text.txt_json import load_json, save_json

from jvi.geo.rectangle import Rect
from jvi.geo.size2d import Size
from jvi.image.tile import PanoramaInfo, TileInfo


def _sample_pano() -> PanoramaInfo:
    return PanoramaInfo(
        size=Size.new(1024, 768),
        background="/data/bg.png",
        tiles=[
            TileInfo(file="/data/t0.png", rect=Rect.new(0, 0, 256, 256)),
            TileInfo(file="/data/t1.png", rect=Rect.new(256, 0, 256, 256)),
        ],
    )


def test_panorama_info_json_round_trip(tmp_path: Path) -> None:
    """save_json -> load_json 真正跑通 (jvi_tile_viewer 的调用路径)."""
    info = _sample_pano()
    out = tmp_path / "pano.json"

    save_json(info, out)
    loaded = load_json(out, PanoramaInfo).unwrap()

    assert isinstance(loaded, PanoramaInfo)
    assert loaded.size == Size.new(1024, 768)
    assert loaded.background == "/data/bg.png"
    assert len(loaded.tiles) == 2
    assert loaded.tiles[0].file == "/data/t0.png"
    assert loaded.tiles[1].rect == Rect.new(256, 0, 256, 256)


def test_panorama_info_default_tiles() -> None:
    """tiles 默认为空列表, 可后续 append (PanoramaInfo 必须可变)."""
    info = PanoramaInfo(size=Size.new(100, 100), background=None)
    assert info.tiles == []
    info.tiles.append(TileInfo(file="/a.png", rect=Rect.new(0, 0, 10, 10)))
    assert len(info.tiles) == 1
