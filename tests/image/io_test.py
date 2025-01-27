from jvi.drawing.color import COLORS7
from jvi.image.io import *
from tests.consts import ASSETS_DIR, LENA_PATH, LENA_SIZE


def test_load_image() -> None:
    file = LENA_PATH
    # file = "/data/site-c/dates/2024-11-08/image/1_0_14-57-20.003.jpg"
    image = ImageNda.load(file)
    assert image.size() == LENA_SIZE
    print(image.size())


def test_save_images() -> None:
    images = [ImageNda(Size(352, 288), color=c) for c in COLORS7]
    # exts = ['.mp4', '.gif', '.png', '.webp']
    exts = [".gif", ".png", ".webp"]
    file = Path("/data/scratch/test_save_images")

    for ext in exts:
        file = file.with_suffix(ext)

        file.unlink(True)
        save_images(images, file, fps=0.5)
        assert file.is_file()  # vlc 不正常, 用 smplayer


def test_trace_image() -> None:
    pass


def capture_test() -> None:
    file = "/data/site-g/film/video/没事偷着乐.rmvb"

    capture = Capture(file)
    image = capture.at(3000)
    assert image
    image.save("a.jpg")
    image = capture.at(3060)
    assert image
    image.save("a.jpg")
    image = capture.at(3100)
    assert image
    image.save("a.jpg")
    print(image, capture.position())


if __name__ == "__main__":
    capture_test()
