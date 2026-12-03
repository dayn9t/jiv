from jvi.geo.size2d import Size
from jvi.video.capture import Capture
from tests.consts import VIDEO_PATH


def test_capture() -> None:
    # 只依赖三件事实：能打开、原始尺寸 960×540、时长够按 0.2 帧/秒取到 6 帧。
    # 真实录像不进仓（仓在 GitHub 上是公开的），见 assets/video/README.md
    file = VIDEO_PATH / "testsrc2-960x540-25fps-30s.mp4"

    capture = Capture(file)
    print(file)
    assert capture.is_opened()
    ok = capture.set_fps(0.2)
    assert ok
    assert capture.fps() == 0.2
    print("fps:", capture.fps())
    size = capture.video_size()
    print("size:", size)

    frames = []
    for i in range(1, 10001):
        r = capture.read_frame()
        if r.is_null():
            break
        frame = r.unwrap()
        print(f"#{i} {frame}")
        size.width -= 1
        size.height -= 1
        capture.set_size(size)
        frames.append(frame)
        # frame.data.save("frame_%04d.jpg" % i)

    assert frames[0].number == 0
    assert frames[0].data.size() == Size(width=960, height=540)

    assert frames[5].number == 5
    assert frames[5].data.size() == Size(width=955, height=535)


if __name__ == "__main__":
    test_capture()
