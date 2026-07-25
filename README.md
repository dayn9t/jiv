# JIV

图像 & 视频基础库。基于 OpenCV / NumPy / Pydantic，提供二维几何、图像处理、视频采集、模板匹配与绘制原语，以及一组命令行工具。

## 依赖

- Python `~=3.12.0`
- 核心库：`numpy`、`opencv-contrib-python`、`Pillow`、`pydantic`、`rustshed`、`typer`、`loguru`、`arrow`、`imageio`
- 兄弟库：[`jcx`](file:///home/jiang/cc/py/jcx)（本地路径依赖，通用基础工具）

## 安装

```bash
uv sync
```

## 模块结构

| 模块 | 职责 |
|------|------|
| `jvi.geo` | 二维几何：点 / 尺寸 / 矩形 / 多边形 / 线段 / 坐标变换 |
| `jvi.image` | 图像抽象（`Image` Protocol）与 NumPy 实现、IO、处理、统计、瓦片、绘制 |
| `jvi.video` | 视频采集（`Capture`） |
| `jvi.match` | 特征匹配（SIFT/FLANN）、模板匹配 |
| `jvi.drawing` | 颜色常量、绘制形状 |
| `jvi.gui` | 图像 / 视频查看器 |
| `jvi.bin` | 命令行工具 |
| `jvi.number` | 数值原语（`Real` / `real_2d` / 对齐函数） |

## 库用法

```python
from jvi.geo.size2d import Size
from jvi.geo.rectangle import Rect
from jvi.image.image_nda import ImageNda

size = Size.new(1920, 1080)   # Pydantic v2: 用关键字或 .new() 构造
rect = Rect.new(0, 0, 100, 100)
```

## 命令行工具

全部以 typer 实现，`uv run <命令> --help` 查看用法：

| 命令 | 用途 |
|------|------|
| `jvi_extract_frames` | 按固定间隔抽取视频关键帧，以帧绝对时间命名 |
| `jvi_resize` | 图片缩放，可选中心裁切 |
| `jvi_cut` | 图片按最短边切分为正方形瓦片 |
| `jvi_letterbox` | 图片居中嵌入灰色画布 |
| `jvi_blur` | 图片模糊 |
| `jvi_img2video` | 图片序列合成视频 |
| `jvi_video2img` | 交互式视频抓帧（空格保存） |
| `jvi_superres` | 图片超分辨率重建（EDSR x2/3/4） |
| `jvi_ff_remux` | 批量视频转码（ffmpeg 封装） |
| `jvi_imp` | 图片形状 + 像素值直方图 |
| `jvi_tile_dir` | 目录图片瓦片平铺为全景信息 |
| `jvi_tile_match` | 瓦片模板匹配，输出全景 JSON |
| `jvi_tile_viewer` | 瓦片全景查看/导出 |

```bash
uv run jvi_extract_frames <视频目录> <输出目录> --interval 30
uv run jvi_resize src.png dst.png --crop-size 256x256
```

> 注：`jvi/bin/` 另有 `jvi_box` / `jvi_infrared` / `jvi_ff_split`（开发调试脚本）与 `jvi_blur_x` / `jvi_tks`（依赖缺失，待清理），未注册为入口点。

## 开发

```bash
uv run pytest                  # 测试（61 用例）
uv run ruff check .            # lint
uv run ruff format .           # 格式化
uv run pyright                 # 类型检查（basic）
uv run pre-commit run --all-files
```
