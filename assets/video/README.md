# assets/video — 测试用视频

| 文件 | 是什么 |
|---|---|
| `testsrc2-960x540-25fps-30s.mp4` | 生成的测试片：ffmpeg 的 `testsrc2` 画面，960×540、25 帧/秒、30 秒、750 帧，H.264，无音轨 |

`tests/video/capture_test.py` 只依赖三件事实：能打开、原始尺寸 960×540、时长够按 0.2 帧/秒取到 6 帧。

重新生成（内容相同；字节随 ffmpeg 与 x264 的版本变）：

```bash
ffmpeg -f lavfi -i "testsrc2=size=960x540:rate=25" -t 30 \
    -c:v libx264 -profile:v high -pix_fmt yuv420p -crf 32 -preset medium -movflags +faststart \
    assets/video/testsrc2-960x540-25fps-30s.mp4
```

**真实录像不要放进这个仓**：它在 GitHub 上是公开的。原先这里的 `quyang-street.mp4`（行车记录仪片段，26.9 MB）
2026-12-03 挪到了 `/home/jiang/ws/assets/video/`，来历与校验值见那边的 `README.md`。
