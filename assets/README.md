# assets — 测试与演示用的样例

这个仓在 GitHub 上是公开的（`dayn9t/jiv`）。**这里只放可再生的、不带客户现场内容的样例**：
生成的测试片、标准测试图、装饰图。

- 真实录像、客户现场的监控帧，一律不放进来；需要真实样本做实验时，从仓外的素材目录取，
  现在的位置是 `/home/jiang/ws/assets/`（说明见那边的 `README.md`）。
- 2026-12-03 之前这里带着一段行车记录仪片段（`video/quyang-street.mp4`）和 14 张客户现场的监控帧
  （`match/` 8 张、`infrared/` 6 张），已全部挪到那个素材目录，并从本仓的 git 历史里去掉。

| 目录 / 文件 | 是什么 |
|---|---|
| `video/testsrc2-960x540-25fps-30s.mp4` | 生成的测试片，见 `video/README.md` |
| `infrared/rainbow.jpg` | 一条调色条（渐变色带），`jvi.bin.jvi_infrared` 用它做调色板 |
| `black_flower.jpg` | 装饰纹理 |
| `lena.jpg` | 标准测试图，多个图像测试用它 |
