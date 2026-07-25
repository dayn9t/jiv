# jvi

图像 & 视频基础库。OpenCV / NumPy / Pydantic 上层的几何、图像、视频、匹配、绘制原语 + 命令行工具。

## 技术栈

- Python `~=3.12.0`，包管理 `uv`，构建 `hatchling`
- lint/format `ruff`（`select=ALL`），类型检查 `pyright`（basic），测试 `pytest`
- 配置对齐兄弟库 [`jcx`](file:///home/jiang/cc/py/jcx)（`ruff.toml` / `.pre-commit-config.yaml` / pyproject 工具段一致）

## 模块布局

`geo`（几何原语）· `image`（`Image` Protocol + `ImageNda` 实现、IO/处理/统计/瓦片）· `video`（采集）· `match`（SIFT/FLANN 特征匹配、模板匹配）· `drawing`（颜色/形状）· `gui`（查看器）· `bin`（CLI）· `number`（数值原语）· `common`（资源路径）。

## 关键约定

- **Pydantic v2**：`Size`/`Point`/`Rect` 等 `BaseModel` 不可用位置参数构造，须关键字 `Size(width=.., height=..)` 或类方法 `Size.new(..)`。
- **`jvi.number`**：`jcx.m.number` 已被 jcx 移除，`Real` / `Real1_2D` / `real_2d` / `align_down` / `align_round` 本地化于此后由 jvi 独占维护。
- **依赖边界**：jvi 依赖 jcx（本地路径），不得反向依赖；新增通用数值/文件工具先看 jcx 是否已提供。
- 中文 docstring/注释为主，代码与对外标识符 English。

## 常用命令

```bash
uv sync                        # 安装/同步依赖
uv run pytest                  # 全量测试
uv run ruff check --fix .      # lint + 安全修复
uv run pyright                 # 类型检查
```
