from jvi.geo.size2d import SIZE_HD
from jvi.gui.video_viewer import VideoViewer


def main() -> None:
    file = "file:///data/site-d/2021-08-19/1.mp4"
    # file = '/data/site-f/nano_test/data/1.h264'

    win = VideoViewer(file, "title", SIZE_HD)
    print("frame count:", win.image_count())
    print("video size:", win.image_size())
    win.run()


if __name__ == "__main__":
    main()
