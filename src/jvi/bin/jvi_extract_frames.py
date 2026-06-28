#!/usr/bin/env python3
"""按固定间隔从视频抽取关键帧, 以帧的绝对时间命名.

流程: ffprobe 一次性提取每段视频所有关键帧 PTS -> 按间隔选最近关键帧 ->
ffmpeg fast-seek 只解码单帧 (HEVC 解码 CPU 消耗极低).

文件名用帧的真实绝对时间, 即 "视频开始时间(取自相对路径的日期/时间) +
关键帧 PTS", 格式: <相对路径前缀>_<YYYY-MM-DD>_<HH-MM-SS.mmm>.jpg

例: 源 2/0/2026-06-16/16-00-02.000.mkv, 帧PTS=0.500
    -> 2_0_2026-06-16_16-00-02.500.jpg
"""

from __future__ import annotations

import re
import subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta
from pathlib import Path
from typing import Annotated

import typer
from loguru import logger

app = typer.Typer(help="按固定间隔抽取视频关键帧, 以帧绝对时间命名")

_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
_TIME_RE = re.compile(r"^(\d{2})-(\d{2})-(\d{2})\.(\d{3})$")
_PTS_INVALID = {"", "N/A"}


def parse_video_meta(rel_path: Path) -> tuple[str, datetime]:
    """从相对路径解析输出前缀与视频开始绝对时间.

    期望路径形如 <prefix...>/<YYYY-MM-DD>/<HH-MM-SS.mmm>.<ext>.
    prefix = 日期目录之前的所有路径段, "/" -> "_".

    Raises:
        ValueError: 路径不含可识别的日期或时间段.

    """
    parts = list(rel_path.parts)
    date_idx = next((i for i, p in enumerate(parts) if _DATE_RE.match(p)), None)
    time_match = _TIME_RE.match(rel_path.stem)
    if date_idx is None or time_match is None:
        raise ValueError(f"路径不符合 日期/时间 格式: {rel_path}")

    date_str = parts[date_idx]
    prefix = "_".join(parts[:date_idx])
    start_dt = datetime.strptime(f"{date_str} {rel_path.stem}", "%Y-%m-%d %H-%M-%S.%f")
    return prefix, start_dt


def format_clock(dt: datetime) -> str:
    """格式化为 HH-MM-SS.mmm (沿用源文件名约定, 用 - 不用 :)."""
    return f"{dt.hour:02d}-{dt.minute:02d}-{dt.second:02d}.{dt.microsecond // 1000:03d}"


def frame_filename(prefix: str, start_dt: datetime, pts: float) -> str:
    """生成单帧输出文件名 = 前缀_日期_开始时间+PTS."""
    frame_dt = start_dt + timedelta(seconds=pts)
    return f"{prefix}_{frame_dt:%Y-%m-%d}_{format_clock(frame_dt)}.jpg"


def run(cmd: list[str]) -> subprocess.CompletedProcess[str]:
    """运行子进程, 失败抛 CalledProcessError (含 stderr)."""
    return subprocess.run(cmd, capture_output=True, text=True, check=True)


def probe_duration(mkv: Path, ffprobe: str) -> float:
    """获取视频时长(秒)."""
    cp = run(
        [
            ffprobe,
            "-loglevel",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "csv=p=0",
            str(mkv),
        ]
    )
    return float(cp.stdout.strip())


def probe_keyframes(mkv: Path, ffprobe: str) -> list[float]:
    """提取所有关键帧 PTS(秒), skip_frame nokey 低 CPU."""
    cp = run(
        [
            ffprobe,
            "-loglevel",
            "error",
            "-select_streams",
            "v:0",
            "-skip_frame",
            "nokey",
            "-show_entries",
            "frame=pts_time",
            "-of",
            "csv=p=0",
            str(mkv),
        ]
    )
    pts_list: list[float] = []
    for line in cp.stdout.splitlines():
        token = line.strip()
        if token in _PTS_INVALID:
            continue
        pts_list.append(float(token))
    return pts_list


def select_keyframe(keyframes: list[float], target: float) -> float | None:
    """选出与 target 绝对差最小的关键帧 PTS, 无关键帧返回 None."""
    if not keyframes:
        return None
    return min(keyframes, key=lambda p: abs(p - target))


def extract_frame(mkv: Path, pts: float, dst: Path, q: int, ffmpeg: str) -> None:
    """fast-seek 到关键帧 PTS, 只抽取 1 帧为 JPEG."""
    run(
        [
            ffmpeg,
            "-loglevel",
            "error",
            "-ss",
            f"{pts:.6f}",
            "-i",
            str(mkv),
            "-frames:v",
            "1",
            "-q:v",
            str(q),
            "-y",
            str(dst),
        ]
    )


def process_video(
    mkv: Path,
    src_root: Path,
    dst_dir: Path,
    interval: int,
    q: int,
    force: bool,
    ffmpeg: str,
    ffprobe: str,
) -> tuple[int, int]:
    """处理单个视频, 返回 (成功帧数, 目标帧数)."""
    rel = mkv.relative_to(src_root)
    try:
        prefix, start_dt = parse_video_meta(rel)
    except ValueError as e:
        logger.error("跳过 {}: {}", mkv, e)
        return 0, 0

    duration = probe_duration(mkv, ffprobe)
    keyframes = probe_keyframes(mkv, ffprobe)
    if not keyframes:
        logger.warning("未提取到关键帧, 跳过: {}", mkv)
        return 0, 0

    targets = list(range(0, int(duration), interval))
    used: set[float] = set()
    success = 0
    for t in targets:
        pts = select_keyframe(keyframes, t)
        if pts is None or pts in used:
            continue
        used.add(pts)
        dst = dst_dir / frame_filename(prefix, start_dt, pts)
        if dst.exists() and not force:
            success += 1
            continue
        try:
            extract_frame(mkv, pts, dst, q, ffmpeg)
            success += 1
        except subprocess.CalledProcessError as e:
            logger.error("抽帧失败 {} @{}s: {}", mkv.name, pts, e.stderr.strip())

    logger.info("{}: {}/{} 帧", rel, success, len(targets))
    return success, len(targets)


@app.command()
def main(
    src_dir: Annotated[Path, typer.Argument(help="视频根目录(递归搜索)")],
    dst_dir: Annotated[Path, typer.Argument(help="输出图像目录")],
    interval: Annotated[int, typer.Option(help="采样间隔(秒)")] = 30,
    quality: Annotated[int, typer.Option(help="JPEG 质量 q:v (2=高, 5=低)")] = 2,
    jobs: Annotated[int, typer.Option(help="并行处理视频数, 1=串行")] = 1,
    force: Annotated[bool, typer.Option(help="覆盖已存在的输出文件")] = False,
    ext: Annotated[str, typer.Option(help="视频扩展名")] = ".mkv",
    limit: Annotated[int, typer.Option(help="只处理前 N 个视频, 0=全部")] = 0,
    ffmpeg_bin: Annotated[str, typer.Option(help="ffmpeg 可执行文件")] = "ffmpeg",
    ffprobe_bin: Annotated[str, typer.Option(help="ffprobe 可执行文件")] = "ffprobe",
) -> None:
    """抽取 src_dir 下所有视频的关键帧到 dst_dir, 以帧绝对时间命名."""
    src_dir = src_dir.resolve()
    dst_dir = dst_dir.resolve()
    dst_dir.mkdir(parents=True, exist_ok=True)

    videos = sorted(src_dir.rglob(f"*{ext}"))
    if limit > 0:
        videos = videos[:limit]
    if not videos:
        logger.error("未找到视频 (*{}): {}", ext, src_dir)
        raise typer.Exit(1)

    logger.info(
        "视频: {}, 间隔: {}s, 质量: q{}, 并行: {}, 输出: {}",
        len(videos),
        interval,
        quality,
        jobs,
        dst_dir,
    )

    def proc(m: Path) -> tuple[int, int]:
        return process_video(
            m, src_dir, dst_dir, interval, quality, force, ffmpeg_bin, ffprobe_bin
        )

    total_ok = total_tgt = 0
    if jobs <= 1:
        for m in videos:
            ok, tgt = proc(m)
            total_ok += ok
            total_tgt += tgt
    else:
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            futures = {pool.submit(proc, m): m for m in videos}
            for fut in as_completed(futures):
                try:
                    ok, tgt = fut.result()
                    total_ok += ok
                    total_tgt += tgt
                except (OSError, subprocess.CalledProcessError, ValueError) as e:
                    # CLI 批处理编排: 单视频失败 (ffprobe/ffmpeg 调用失败、路径/元数据
                    # 解析错误) 不应中断整个批次, 记录后继续处理其余视频.
                    logger.error("视频处理异常 {}: {}", futures[fut].name, e)

    logger.info("完成! 共 {}/{} 帧 -> {}", total_ok, total_tgt, dst_dir)


if __name__ == "__main__":
    app()
